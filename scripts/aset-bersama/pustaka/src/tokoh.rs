//! Tokoh Microsoft Rocketbox: penempatan, pose tulang, dan helm terbang.
//! Tokoh menghadap +Z pada `yaw` 0. Tulang dewasa bernama `Bip01 …`, tulang anak `Bip02 …`.
use crate::{bentuk::grid, muat::skala_uv};
use fframes::three_d::*;
use std::path::Path;

/// Tokoh Rocketbox.
pub struct Orang {
    pub m: Model,
}
impl Orang {
    pub fn taruh(
        &self,
        s: &mut Scene,
        p: Vec3,
        yaw: f32,
        klip: &str,
        t: f32,
        lengan: (f32, f32),
    ) -> ModelInstance {
        let i = self.m.add_to(s, None);
        for id in s.descendants(i.root) {
            if let Some(m) = s[id].material_mut() {
                m.roughness = m.roughness.max(0.78);
            }
        }
        s[i.root].position = p;
        s[i.root].rotation = Quat::from_rotation_y(yaw);
        if let Some(c) = self.m.animation(klip) {
            i.play(s, c, t);
        }
        // Rapatkan lengan atas ke badan pada sumbu hadap.
        let hadap = Quat::from_rotation_y(yaw) * Vec3::Z;
        let anak = s.descendants(i.root);
        for (n, a) in [
            ("Bip01 L UpperArm", -lengan.0),
            ("Bip01 R UpperArm", lengan.1),
        ] {
            if let Some(id) = anak
                .iter()
                .copied()
                .find(|q| s[*q].name.as_deref() == Some(n))
            {
                let induk = s[id].parent().map_or(Quat::IDENTITY, |q| {
                    s.world_matrix(q).to_scale_rotation_translation().1
                });
                let r = induk.inverse() * Quat::from_axis_angle(hadap, a) * induk;
                s[id].rotation = r * s[id].rotation;
            }
        }
        i
    }
    /// Tambahkan klip `<dir>/<nama>.glb` dari `models/gerak`, lalu pakai namanya seperti klip bawaan.
    /// Klip dipetakan lewat nama tulang, jadi berlaku untuk semua tokoh, termasuk anak.
    /// Panggil di konstruktor.
    pub fn muat_gerak(&mut self, dir: impl AsRef<Path>, nama: &[&str]) {
        let s = &self.m.scene;
        let betis = |s: &Scene| {
            s.nodes()
                .find(|(_, n)| n.name.as_deref().is_some_and(|n| n.ends_with(" L Calf")))
                .map_or(1., |(_, n)| n.position.length())
        };
        for n in nama {
            let g = crate::muat::glb(dir.as_ref().join(format!("{n}.glb")));
            let k = betis(s) / betis(&g.scene);
            let mut klip = g.animations.into_iter().next().expect("klip");
            klip.name = (*n).to_owned();
            klip.channels.retain_mut(|c| {
                let Some(tulang) = g.scene[c.node].name.as_deref() else {
                    return false;
                };
                let anak = tulang.replace("Bip01", "Bip02");
                let Some((id, _)) = s
                    .nodes()
                    .find(|(_, q)| q.name.as_deref().is_some_and(|q| q == tulang || q == anak))
                else {
                    return false;
                };
                c.node = id;
                match &mut c.keyframes {
                    Keyframes::Rotation(_) => true,
                    // Panjang tulang milik tokoh dipertahankan. Hanya badan yang berpindah.
                    Keyframes::Translation(v) if tulang == "Bip01" => {
                        v.iter_mut().for_each(|p| *p *= k);
                        true
                    }
                    _ => false,
                }
            });
            self.m.animations.push(klip);
        }
    }
    /// Buat klip berjalan di tempat dan kembalikan lajunya dalam meter per detik.
    /// Geser tokoh dengan laju itu agar telapak kaki tidak meluncur di tanah.
    pub fn di_tempat(&mut self, klip: &str) -> f32 {
        let Some(c) = self.m.animations.iter_mut().find(|c| c.name == klip) else {
            return 0.;
        };
        let mut laju = 0.;
        for q in &mut c.channels {
            let (Keyframes::Translation(v), Some(&akhir)) = (&mut q.keyframes, q.times.last())
            else {
                continue;
            };
            let awal = q.times[0];
            let geser = (v[v.len() - 1] - v[0]) * vec3(1., 0., 1.);
            for (p, t) in v.iter_mut().zip(&q.times) {
                *p -= geser * ((t - awal) / (akhir - awal));
            }
            laju = geser.length() / (akhir - awal);
        }
        laju
    }
    /// Mainkan beberapa klip berurutan: `(nama, detik mulai, berulang)`.
    /// Pose berpindah halus selama `alih` detik. Klip yang tidak berulang berhenti di pose akhirnya,
    /// dan klip berikutnya melanjutkan dari titik itu. Arah hadap tidak dilanjutkan: setelah klip berbelok,
    /// panggil `taruh` dengan `yaw` baru.
    pub fn urut(
        &self,
        s: &mut Scene,
        i: &ModelInstance,
        klip: &[(&str, f32, bool)],
        t: f32,
        alih: f32,
    ) {
        let kini = klip.iter().rposition(|k| k.1 <= t).unwrap_or(0);
        // Letak badan disambung: tiap klip mulai dari titik akhir klip sebelumnya.
        let (mut geser, mut akhir, mut letak) = (Vec3::ZERO, None, None);
        for (n, (nama, mulai, ulang)) in klip.iter().enumerate().take(kini + 1) {
            let Some(c) = self.m.animation(nama) else {
                continue;
            };
            let u = (t - mulai).max(0.);
            let v = if *ulang && c.duration > 0. {
                u % c.duration
            } else {
                u
            };
            if let (Some(a), Some(z), Some(q)) = (
                self.letak(c, 0.),
                self.letak(c, c.duration),
                self.letak(c, v),
            ) {
                geser += akhir.map_or(Vec3::ZERO, |q: Vec3| q - a);
                akhir = Some(if *ulang { a } else { z });
                letak = Some(geser + q);
            }
            if n + 1 < kini {
                continue;
            }
            let k = if n == kini && n > 0 {
                crate::gerak::ease(u, 0., alih.max(1e-3))
            } else {
                1.
            };
            if *ulang {
                i.blend(s, c, u, k);
            } else {
                c.apply(s, i.offset, u, k);
            }
        }
        // Pose dibaurkan, tetapi letak mendatar mengikuti klip terakhir agar lajunya tidak melonjak.
        if let (Some(id), Some(q)) = (cari(s, i.root, "Bip01"), letak) {
            s[id].position.x = q.x;
            s[id].position.z = q.z;
        }
    }
    /// Letak mendatar badan pada detik `t` di dalam klip.
    fn letak(&self, c: &AnimationClip, t: f32) -> Option<Vec3> {
        c.channels.iter().find_map(|q| {
            let nama = self.m.scene[q.node].name.as_deref();
            let Keyframes::Translation(v) = &q.keyframes else {
                return None;
            };
            if !matches!(nama, Some("Bip01" | "Bip02")) || v.is_empty() {
                return None;
            }
            let b = q.times.partition_point(|x| *x <= t).min(v.len() - 1);
            let a = b.saturating_sub(1);
            let k = (t - q.times[a]) / (q.times[b] - q.times[a]).max(1e-6);
            Some(v[a].lerp(v[b], k.clamp(0., 1.)) * vec3(1., 0., 1.))
        })
    }
    pub fn tulang(&self, s: &Scene, i: &ModelInstance, nama: &str) -> Vec3 {
        s.descendants(i.root)
            .into_iter()
            .find(|q| {
                s[*q]
                    .name
                    .as_deref()
                    .is_some_and(|n| n == nama || n == nama.replace("Bip01", "Bip02"))
            })
            .map_or(Vec3::ZERO, |q| s.world_position(q))
    }
}
fn cari(s: &Scene, akar: NodeId, nama: &str) -> Option<NodeId> {
    // Tokoh anak memakai nama tulang Bip02.
    let lain = nama.replace("Bip01", "Bip02");
    s.descendants(akar).into_iter().find(|q| {
        s[*q]
            .name
            .as_deref()
            .is_some_and(|n| n == nama || n == lain)
    })
}
/// Putar `tulang` agar sendi berikutnya menunjuk ke arah dunia `d`.
pub fn arah(s: &mut Scene, i: &ModelInstance, tulang: &str, anak: &str, d: Vec3) {
    let (Some(a), Some(b)) = (cari(s, i.root, tulang), cari(s, i.root, anak)) else {
        return;
    };
    let kini = (s.world_position(b) - s.world_position(a)).normalize_or(Vec3::Y);
    let q = Quat::from_rotation_arc(kini, d.normalize_or(Vec3::Y));
    let dunia = s.world_matrix(a).to_scale_rotation_translation().1;
    let induk = s[a].parent().map_or(Quat::IDENTITY, |p| {
        s.world_matrix(p).to_scale_rotation_translation().1
    });
    s[a].rotation = induk.inverse() * q * dunia;
}
/// Duduk di papan perahu `m` pada titik lokal `p`, menghadap haluan, `dayung` berisi bahan kayu dan laju kayuhan.
pub fn duduk(
    s: &mut Scene,
    o: &Orang,
    m: Mat4,
    p: Vec3,
    f: f32,
    klip: &str,
    dayung: Option<(&Material, f32)>,
) -> ModelInstance {
    let (_, q, _) = m.to_scale_rotation_translation();
    let depan = q * -Vec3::X;
    let yaw = depan.x.atan2(depan.z);
    let w = m.transform_point3(p);
    let i = o.taruh(s, w, yaw, klip, (f / 30.).rem_euclid(1.9), (0., 0.));
    let pinggul = o.tulang(s, &i, "Bip01 Pelvis");
    s[i.root].position += w + Vec3::Y * 0.18 - pinggul;
    let kanan = depan.cross(Vec3::Y).normalize_or(Vec3::X);
    // Tungkai diselonjorkan di lantai perahu supaya tidak menembus lambung.
    for (sisi, k) in [("R", 1.), ("L", -1.)] {
        let n = |a: &str| format!("Bip01 {sisi} {a}");
        arah(
            s,
            &i,
            &n("Thigh"),
            &n("Calf"),
            depan + Vec3::Y * 0.30 + kanan * k * 0.16,
        );
        arah(s, &i, &n("Calf"), &n("Foot"), depan * 0.9 - Vec3::Y * 0.42);
        arah(s, &i, &n("Foot"), &n("Toe0"), depan * 0.45 + Vec3::Y * 0.85);
    }
    if let Some((kayu, laju)) = dayung {
        let k = (f * 0.13 * laju).sin();
        arah(
            s,
            &i,
            "Bip01 Spine1",
            "Bip01 Neck",
            Vec3::Y + depan * (0.16 + 0.10 * k),
        );
        arah(
            s,
            &i,
            "Bip01 R UpperArm",
            "Bip01 R Forearm",
            -Vec3::Y * 0.75 + depan * (0.55 + 0.2 * k) + kanan * 0.25,
        );
        arah(
            s,
            &i,
            "Bip01 R Forearm",
            "Bip01 R Hand",
            depan * 0.9 + kanan * 0.35 - Vec3::Y * 0.10,
        );
        arah(
            s,
            &i,
            "Bip01 L UpperArm",
            "Bip01 L Forearm",
            -Vec3::Y * 0.6 + depan * (0.75 + 0.2 * k) - kanan * 0.05,
        );
        arah(
            s,
            &i,
            "Bip01 L Forearm",
            "Bip01 L Hand",
            depan * 0.65 + kanan * 0.75 + Vec3::Y * 0.12,
        );
        let (a, b) = (
            o.tulang(s, &i, "Bip01 L Hand"),
            o.tulang(s, &i, "Bip01 R Hand"),
        );
        let t = (b - a).normalize_or(kanan);
        let t = (t + kanan * 0.4 - Vec3::Y * 0.75).normalize();
        let g = Geometry::merge([
            Geometry::cylinder(0.019, 0.021, 1.9, 9),
            Geometry::sphere(1., 18, 14)
                .scale(0.105, 0.27, 0.014)
                .translate(0., -1.13, 0.),
        ]);
        let q = Quat::from_rotation_arc(-Vec3::Y, t);
        s.add(
            Node::mesh(skala_uv(g, 0.4, 2.), kayu.clone().color(Rgb::hex(0xf0c890)))
                .with_position((a + b) * 0.5 + t * 0.35)
                .with_rotation(q),
        );
    }
    i
}
/// Kepala menengadah ke titik `t`, dada ikut sedikit.
pub fn tengok(s: &mut Scene, o: &Orang, i: &ModelInstance, t: Vec3, k: f32) {
    let kepala = o.tulang(s, i, "Bip01 Head");
    let leher = o.tulang(s, i, "Bip01 Neck");
    let kini = (kepala - leher).normalize_or(Vec3::Y);
    let d = (t - kepala).normalize_or(Vec3::Z);
    let hadap = s[i.root].rotation * Vec3::Z;
    let belakang = -vec3(d.x, 0., d.z).normalize_or(hadap);
    let a = d.y.clamp(-0.4, 1.) * k;
    arah(
        s,
        i,
        "Bip01 Neck",
        "Bip01 Head",
        kini + belakang * (a * 0.75) + Vec3::Y * 0.1,
    );
    let Some(id) = cari(s, i.root, "Bip01 Head") else {
        return;
    };
    // Muka dipaling pada sumbu samping dan sumbu tegak.
    let samping = Vec3::Y.cross(vec3(d.x, 0., d.z)).normalize_or(Vec3::X);
    let mut putar = Quat::from_axis_angle(samping, -a * 0.55);
    let datar = vec3(d.x, 0., d.z).normalize_or(hadap);
    let sudut = hadap.cross(datar).y.asin().clamp(-0.7, 0.7) * k;
    putar *= Quat::from_rotation_y(sudut);
    let dunia = s.world_matrix(id).to_scale_rotation_translation().1;
    let induk = s[id].parent().map_or(Quat::IDENTITY, |p| {
        s.world_matrix(p).to_scale_rotation_translation().1
    });
    s[id].rotation = induk.inverse() * putar * dunia;
}
/// Lengan `sisi` menunjuk ke titik `t`; `k` 0..1.
pub fn tunjuk(s: &mut Scene, o: &Orang, i: &ModelInstance, sisi: &str, t: Vec3, k: f32) {
    let n = |a: &str| format!("Bip01 {sisi} {a}");
    let bahu = o.tulang(s, i, &n("UpperArm"));
    let siku = o.tulang(s, i, &n("Forearm"));
    let tangan = o.tulang(s, i, &n("Hand"));
    let d = (t - bahu).normalize_or(Vec3::Y);
    let a = (siku - bahu)
        .normalize_or(-Vec3::Y)
        .lerp(d - Vec3::Y * 0.10, k);
    let b = (tangan - siku).normalize_or(-Vec3::Y).lerp(d, k);
    arah(s, i, &n("UpperArm"), &n("Forearm"), a);
    arah(s, i, &n("Forearm"), &n("Hand"), b);
}
/// Lengan menggantung santai di samping badan.
pub fn lemas(s: &mut Scene, i: &ModelInstance, yaw: f32, t: f32) {
    let h = Quat::from_rotation_y(yaw) * Vec3::Z;
    let kanan = h.cross(Vec3::Y);
    for (sisi, k) in [("R", 1.), ("L", -1.)] {
        let n = |a: &str| format!("Bip01 {sisi} {a}");
        let a = 0.03 * (t * 1.7 + k).sin();
        arah(
            s,
            i,
            &n("UpperArm"),
            &n("Forearm"),
            -Vec3::Y + kanan * k * 0.20 - h * 0.05,
        );
        arah(
            s,
            i,
            &n("Forearm"),
            &n("Hand"),
            -Vec3::Y + kanan * k * 0.05 + h * (0.22 + a),
        );
    }
}
/// Lengan pilot ke kemudi, rapat di dalam kokpit.
pub fn kemudi(s: &mut Scene, i: &ModelInstance, h: Vec3) {
    let kanan = h.cross(Vec3::Y);
    for (sisi, k) in [("R", 1.), ("L", -1.)] {
        let n = |a: &str| format!("Bip01 {sisi} {a}");
        arah(s, i, &n("UpperArm"), &n("Forearm"), -Vec3::Y + h * 0.3);
        arah(
            s,
            i,
            &n("Forearm"),
            &n("Hand"),
            h - kanan * k * 0.45 - Vec3::Y * 0.5,
        );
    }
}
/// Turunkan atau naikkan tokoh sampai kaki terendahnya menapak di `y`.
pub fn tapak(s: &mut Scene, o: &Orang, i: &ModelInstance, y: f32) {
    let k = o
        .tulang(s, i, "Bip01 L Foot")
        .y
        .min(o.tulang(s, i, "Bip01 R Foot").y);
    s[i.root].position.y += y + 0.085 - k;
}
/// Berdiri di `p` dengan kaki menapak.
#[allow(clippy::too_many_arguments)]
pub fn berdiri(
    s: &mut Scene,
    o: &Orang,
    p: Vec3,
    yaw: f32,
    klip: &str,
    t: f32,
    k: f32,
) -> ModelInstance {
    let i = o.taruh(s, p, yaw, klip, t, (0., 0.));
    s[i.root].scale *= k;
    lemas(s, &i, yaw, t);
    let a = o
        .tulang(s, &i, "Bip01 L Foot")
        .y
        .min(o.tulang(s, &i, "Bip01 R Foot").y);
    s[i.root].position.y += p.y + 0.085 * k - a;
    i
}
/// Berdiri membungkuk, tangan di dekat tanah. `t` 0 tegak, 1 tangan menyentuh lumpur.
pub fn tanam(s: &mut Scene, o: &Orang, p: Vec3, yaw: f32, f: f32, t: f32) -> (ModelInstance, Vec3) {
    let i = o.taruh(
        s,
        p,
        yaw,
        "m_idle_neutral_01",
        (f / 30.).rem_euclid(2.9),
        (0.2, 0.2),
    );
    let h = Quat::from_rotation_y(yaw) * Vec3::Z;
    let kanan = h.cross(Vec3::Y).normalize_or(Vec3::X);
    let b = 0.35 + 0.65 * t;
    arah(
        s,
        &i,
        "Bip01 Spine",
        "Bip01 Spine1",
        Vec3::Y * (1. - 0.75 * b) + h * b,
    );
    arah(
        s,
        &i,
        "Bip01 Spine1",
        "Bip01 Neck",
        Vec3::Y * (1. - 1.12 * b) + h * b,
    );
    arah(
        s,
        &i,
        "Bip01 Neck",
        "Bip01 Head",
        Vec3::Y * (1. - 0.7 * b) + h * b,
    );
    for (sisi, k) in [("R", 1.), ("L", -1.)] {
        let lain = if sisi == "L" { 0.55 } else { 0. };
        arah(
            s,
            &i,
            &format!("Bip01 {sisi} UpperArm"),
            &format!("Bip01 {sisi} Forearm"),
            -Vec3::Y + h * (0.25 + lain * 0.6) + kanan * k * 0.10,
        );
        arah(
            s,
            &i,
            &format!("Bip01 {sisi} Forearm"),
            &format!("Bip01 {sisi} Hand"),
            -Vec3::Y * (1. - lain) + h * (0.30 + lain) - kanan * k * 0.12,
        );
    }
    // Paha ikut tulang punggung di Rocketbox, jadi tungkai ditegakkan lagi.
    for (sisi, k) in [("R", 1.), ("L", -1.)] {
        arah(
            s,
            &i,
            &format!("Bip01 {sisi} Thigh"),
            &format!("Bip01 {sisi} Calf"),
            -Vec3::Y + kanan * k * 0.13 + h * 0.14,
        );
        arah(
            s,
            &i,
            &format!("Bip01 {sisi} Calf"),
            &format!("Bip01 {sisi} Foot"),
            -Vec3::Y + kanan * k * 0.03 - h * 0.10,
        );
        arah(
            s,
            &i,
            &format!("Bip01 {sisi} Foot"),
            &format!("Bip01 {sisi} Toe0"),
            h * 0.9 - Vec3::Y * 0.35,
        );
    }
    let kaki = (o.tulang(s, &i, "Bip01 L Foot") + o.tulang(s, &i, "Bip01 R Foot")) * 0.5;
    s[i.root].position += vec3(p.x - kaki.x, p.y + 0.09 - kaki.y, p.z - kaki.z);
    let tangan = o.tulang(s, &i, "Bip01 R Hand");
    (i, tangan)
}
/// Jongkok: paha terangkat, lengan bertumpu di lutut, kepala tertunduk.
pub fn jongkok(s: &mut Scene, o: &Orang, p: Vec3, yaw: f32, f: f32, tunduk: f32) -> ModelInstance {
    let i = o.taruh(
        s,
        p,
        yaw,
        "m_idle_neutral_01",
        (f / 30.).rem_euclid(2.9),
        (0.2, 0.2),
    );
    let h = Quat::from_rotation_y(yaw) * Vec3::Z;
    let kn = h.cross(Vec3::Y).normalize_or(Vec3::X);
    let nafas = 0.02 * (f * 0.09).sin();
    arah(
        s,
        &i,
        "Bip01 Spine",
        "Bip01 Spine1",
        Vec3::Y * 0.80 + h * 0.60,
    );
    arah(
        s,
        &i,
        "Bip01 Spine1",
        "Bip01 Neck",
        Vec3::Y * (0.74 + nafas) + h * 0.70,
    );
    arah(
        s,
        &i,
        "Bip01 Neck",
        "Bip01 Head",
        Vec3::Y * (0.85 - 0.45 * tunduk) + h * (0.45 + 0.4 * tunduk),
    );
    for (sisi, k) in [("R", 1.), ("L", -1.)] {
        let n = |a: &str| format!("Bip01 {sisi} {a}");
        arah(
            s,
            &i,
            &n("Thigh"),
            &n("Calf"),
            h * 0.88 + Vec3::Y * 0.22 + kn * k * 0.36,
        );
        arah(s, &i, &n("Calf"), &n("Foot"), -Vec3::Y - h * 0.52);
        arah(
            s,
            &i,
            &n("Foot"),
            &n("Toe0"),
            h * 0.95 - Vec3::Y * 0.30 + kn * k * 0.2,
        );
        arah(
            s,
            &i,
            &n("UpperArm"),
            &n("Forearm"),
            h * 0.80 - Vec3::Y * 0.62 + kn * k * 0.22,
        );
        arah(
            s,
            &i,
            &n("Forearm"),
            &n("Hand"),
            h * 0.62 - Vec3::Y * 0.60 - kn * k * 0.42,
        );
    }
    tapak(s, o, &i, p.y);
    i
}
/// Arah hadap badan di bidang datar.
pub fn hadap(s: &Scene, o: &Orang, i: &ModelInstance) -> Vec3 {
    let a = o.tulang(s, i, "Bip01 L UpperArm");
    let b = o.tulang(s, i, "Bip01 R UpperArm");
    (a - b).cross(Vec3::Y).normalize_or(Vec3::Z)
}
/// Helm terbang kulit dan kacamata pilot.
pub fn helm(s: &mut Scene, o: &Orang, i: &ModelInstance) {
    let p = o.tulang(s, i, "Bip01 Head");
    let h = hadap(s, o, i);
    let q = Quat::from_rotation_y(h.x.atan2(h.z));
    let g = s.add(Node::group().with_position(p).with_rotation(q));
    let kulit = Material::standard(0x4a2a17).roughness(0.42).clearcoat(0.25);
    let kubah = grid(40, 26, |a, v| {
        let (t, u) = (a * std::f32::consts::TAU, v * 2.18);
        let muka = t.sin();
        // Tepi depan naik di atas alis, samping turun menutup telinga.
        let u = u * (1. - 0.41 * muka.max(0.).powf(0.7));
        (
            vec3(
                t.cos() * u.sin() * 0.104,
                0.105 + u.cos() * 0.147,
                0.018 + muka * u.sin() * 0.122,
            ),
            vec2(a, v),
        )
    });
    s.add_to(g, Node::mesh(kubah, kulit.clone().double_sided()));
    for k in [-1., 1.] {
        s.add_to(
            g,
            Node::mesh(
                Geometry::torus(0.030, 0.0065, 10, 28),
                Material::metal(0xb89a5c, 0.3),
            )
            .at(k * 0.036, 0.168, 0.138)
            .euler(-0.35, k * 0.30, 0.),
        );
        s.add_to(
            g,
            Node::mesh(
                Geometry::sphere(0.029, 20, 14).scale(1., 1., 0.28),
                Material::standard(0x1c2a2c).roughness(0.05).clearcoat(1.),
            )
            .at(k * 0.036, 0.168, 0.137)
            .euler(-0.35, k * 0.30, 0.),
        );
    }
}
