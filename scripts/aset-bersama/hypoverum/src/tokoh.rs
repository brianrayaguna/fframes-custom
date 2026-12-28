//! The main character: a round white head on a smooth 3D body that moves with recorded
//! human motion.
use crate::gerak::{Jari, Naskah, Sasaran, Sikap, Titik};
use crate::kostum::{Atasan, Kostum, pakaian_kepala};
use crate::kulit::{Bagian, Padat};
use crate::rangka::{Rangka, putar_dunia, raih, setel_dunia};
use crate::wajah::Wajah;
use fframes::{FFramesContext, svgr, three_d::*};
use pustaka_bersama::muat;
use std::sync::Arc;

/// Radius of the head.
pub const KEPALA: f32 = 0.222;
/// The figure is about this tall.
pub const TINGGI: f32 = 1.24;
/// Height of the ankle over the sole.
const MATA_KAKI: f32 = 0.062;
const SISI: [&str; 2] = ["L", "R"];

pub struct Tokoh {
    r: Rangka,
    muka: NodeId,
    pusat: NodeId,
    laju: Vec<(String, f32)>,
}
/// A figure in a scene of one frame.
#[derive(Debug, Clone)]
pub struct Terpasang {
    pub i: ModelInstance,
    pub wajah: Wajah,
    muka: NodeId,
    /// Middle of the head and both wrists, for the camera and for things held.
    pub kepala: Vec3,
    pub tangan: [NodeId; 2],
}
/// A hand that holds a thing at a point of the world. The thumb lies towards
/// `jari x telapak` on the right hand and the other way on the left.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Pegang {
    /// Middle of the handle.
    pub p: Vec3,
    /// Direction of the straight fingers and of the palm.
    pub jari: Vec3,
    pub telapak: Vec3,
    /// Bend of the thumb and the three fingers in radians.
    pub tekuk: Jari,
    /// From the wrist to the handle: along the fingers and out of the palm, in meters.
    pub geser: (f32, f32),
}
impl Pegang {
    pub fn di(p: Vec3, jari: Vec3, telapak: Vec3, tekuk: Jari) -> Self {
        Self {
            p,
            jari,
            telapak,
            tekuk,
            geser: (0.072, 0.040),
        }
    }
    /// Suitcase or bag that hangs from the hand of a figure facing `yaw`.
    pub fn jinjing(p: Vec3, yaw: f32) -> Self {
        let belakang = Quat::from_rotation_y(yaw) * Vec3::NEG_Z;
        Self::di(p, Vec3::NEG_Y, belakang, [0.70, 1.05, 1.05, 1.05])
    }
}
impl Tokoh {
    /// `koleksi` is `projects/aset-bersama`. Takes about a second; call it in the constructor.
    pub fn new(koleksi: &str, k: &Kostum) -> Self {
        let mut r = Rangka::muat(koleksi);
        let bagian = badan(&r, k, &format!("{koleksi}/textures/polyhaven"));
        let kulit = r.kulit();
        let s = &mut r.orang.m.scene;
        for (g, m) in bagian {
            let mut n = Node::mesh(g, m);
            if let Some(q) = n.mesh_mut() {
                q.skin = Some(kulit.clone());
            }
            s.add(n);
        }
        // Everything on the head hangs on its bone.
        let tulang = *r.tulang.get("Head").expect("Head");
        let c = s.world_position(tulang) + vec3(0., KEPALA * 0.86, KEPALA * 0.06);
        let (skala, q, p) = (s.world_matrix(tulang).inverse() * Mat4::from_translation(c))
            .to_scale_rotation_translation();
        let mut n = Node::group().with_position(p).with_rotation(q);
        n.scale = skala;
        let pusat = s.add_to(tulang, n);
        s.add_to(
            pusat,
            Node::mesh(Geometry::sphere(KEPALA, 96, 64), kulit_putih()),
        );
        let muka = s.add_to(
            pusat,
            Node::mesh(
                topeng(),
                Material::standard(0xffffff)
                    .roughness(0.42)
                    .transparent()
                    .opacity(0.),
            )
            .shadows(false, true),
        );
        for (g, m) in pakaian_kepala(k, KEPALA) {
            // A brim would hide the eyes in its shadow.
            s.add_to(pusat, Node::mesh(g, m).shadows(false, true));
        }
        r.orang
            .muat_gerak(format!("{koleksi}/models/gerak"), crate::gerak::KLIP);
        let laju = ["m_walk_neutral_01", "m_walk_slow_01", "m_run_neutral"]
            .map(|n| (n.to_owned(), r.orang.di_tempat(n)))
            .to_vec();
        Self {
            r,
            muka,
            pusat,
            laju,
        }
    }
    /// Meters per second that keep the feet from sliding while `klip` plays.
    pub fn laju(&self, klip: &str) -> f32 {
        self.laju.iter().find(|l| l.0 == klip).map_or(0., |l| l.1)
    }
    fn ids(&self, i: &ModelInstance, sisi: &str, n: [&str; 3]) -> [NodeId; 3] {
        n.map(|n| i.node(self.r.id(&format!("{sisi} {n}"))))
    }
    /// Puts the figure at `letak` on the ground, turned by `yaw` (0 faces +Z), in the pose of
    /// `naskah` at second `t`.
    pub fn pasang(
        &self,
        s: &mut Scene,
        naskah: &Naskah,
        t: f32,
        letak: Vec3,
        yaw: f32,
    ) -> Terpasang {
        let i = self.r.orang.m.add_to(s, None);
        let (kini, dulu, k) = naskah.saat(t);
        let q = Quat::from_rotation_y(yaw);
        s[i.root].position = letak;
        s[i.root].rotation = q;
        let klip: Vec<_> = naskah.klip();
        self.r.orang.urut(s, &i, &klip, t, Naskah::ALIH);
        // The place comes from `letak`, not from the recording.
        let badan = i.node(self.r.id("Bip01"));
        let f = |s: &Sikap| if s.pindah { 1. } else { 0.25 };
        let f = f(&dulu) + (f(&kini) - f(&dulu)) * k.clamp(0., 1.);
        let p = &mut s[badan].position;
        (p.x, p.z) = (p.x * f, p.z * f);
        let m = |f: fn(&Sikap) -> f32| f(&dulu) + (f(&kini) - f(&dulu)) * k;
        // Lean and turn of the chest, then of the head.
        for (n, q) in [
            ("Spine1", toleh(0., m(|s| s.condong), m(|s| s.miring))),
            (
                "Head",
                toleh(m(|s| s.tengok.0), m(|s| s.tengok.1), m(|s| s.tengok.2)),
            ),
        ] {
            let id = i.node(self.r.id(n));
            let w = putar_dunia(s, id);
            setel_dunia(s, id, q0(yaw, q) * w);
        }
        self.kaki(s, &i, q, m(|s| s.turun), letak.y);
        s[i.root].position.y += m(|s| s.naik);
        let jatuh = m(|s| s.jatuh);
        for (n, sisi) in SISI.into_iter().enumerate() {
            let x = if n == 0 { 1. } else { -1. };
            let [a, b, c] = self.ids(&i, sisi, ["UpperArm", "Forearm", "Hand"]);
            // The body is wider than that of the recorded actor.
            let w = putar_dunia(s, a);
            setel_dunia(s, a, q0(yaw, Quat::from_rotation_z(x * 0.17)) * w);
            let klip = (s.world_position(c), putar_dunia(s, c));
            let arah = |g: &Sikap| {
                let l = if n == 0 { g.kiri } else { g.kanan };
                l.map(|l| {
                    let d = match l.dasar {
                        Titik::Dada => s.world_position(i.node(self.r.id("Spine2"))),
                        Titik::Kepala => s.world_position(i.node(self.pusat)),
                    };
                    (d + q * l.p, l)
                })
            };
            let (ka, kb) = (arah(&dulu), arah(&kini));
            let p = |l: &Option<(Vec3, Sasaran)>| l.map_or(klip.0, |l| l.0);
            let r = |l: &Option<(Vec3, Sasaran)>| {
                l.map_or(klip.1, |l| q * telapak(l.1.jari_ke, l.1.telapak))
            };
            let siku =
                |l: &Option<(Vec3, Sasaran)>| l.map_or(vec3(x * 0.5, -0.4, -0.7), |l| l.1.siku);
            let mut tuju = p(&ka).lerp(p(&kb), k);
            tuju = self.keluar(s, &i, tuju, ka.or(kb).is_none_or(|l| !l.1.sentuh));
            if ka.is_some() || kb.is_some() || (tuju - klip.0).length() > 0.004 {
                raih(s, [a, b, c], tuju, q * siku(&ka).lerp(siku(&kb), k));
                let akhir = if ka.is_none() && kb.is_none() {
                    putar_dunia(s, c)
                } else {
                    r(&ka).slerp(r(&kb), k.clamp(0., 1.))
                };
                setel_dunia(s, c, akhir);
            }
            for (l, w) in [(&ka, 1. - k), (&kb, k)] {
                if let Some((_, l)) = l {
                    self.jari(s, &i, sisi, l.jari, w);
                }
            }
        }
        if jatuh.abs() > 1e-3 {
            // Falls over backwards around the heels.
            s[i.root].rotation = q * Quat::from_rotation_x(-jatuh * std::f32::consts::FRAC_PI_2);
            s[i.root].position.y += 0.13 * jatuh;
        }
        Terpasang {
            wajah: naskah.wajah(t),
            muka: i.node(self.muka),
            kepala: s.world_position(i.node(self.pusat)),
            tangan: SISI.map(|n| i.node(self.r.id(&format!("{n} Hand")))),
            i,
        }
    }
    /// Keeps the wrists out of the belly and the head.
    fn keluar(&self, s: &Scene, i: &ModelInstance, mut p: Vec3, kepala: bool) -> Vec3 {
        let c = s.world_position(i.node(self.r.id("Spine1")));
        let r = vec3(0.205, 0.22, 0.185);
        let k = ((p - c) / r).length();
        if k < 1. {
            p = c + (p - c) / k.max(0.05);
        }
        let c = s.world_position(i.node(self.pusat));
        let d = p - c;
        if kepala && d.length() < KEPALA + 0.06 {
            p = c + d.normalize_or(Vec3::Z) * (KEPALA + 0.06);
        }
        p
    }
    /// Lowers the hips by `turun` and keeps both feet where they are, on the ground.
    fn kaki(&self, s: &mut Scene, i: &ModelInstance, q: Quat, turun: f32, tanah: f32) {
        let kaki = SISI.map(|n| self.ids(i, n, ["Thigh", "Calf", "Foot"]));
        let rendah = kaki
            .map(|k| s.world_position(k[2]).y)
            .into_iter()
            .fold(f32::MAX, f32::min);
        s[i.root].position.y += tanah + MATA_KAKI - rendah;
        if turun.abs() < 1e-4 {
            return;
        }
        let telapak = kaki.map(|k| (s.world_position(k[2]), putar_dunia(s, k[2])));
        s[i.root].position.y -= turun;
        for (n, k) in kaki.into_iter().enumerate() {
            let x = if n == 0 { 0.45 } else { -0.45 };
            raih(s, k, telapak[n].0, q * vec3(x, 0., 1.));
            setel_dunia(s, k[2], telapak[n].1);
        }
    }
    fn jari(&self, s: &mut Scene, i: &ModelInstance, sisi: &str, tekuk: [f32; 4], w: f32) {
        for (n, a) in tekuk.into_iter().enumerate() {
            for (j, akhir) in ["", "1", "2"].into_iter().enumerate() {
                let id = self.r.id(&format!("{sisi} Finger{n}{akhir}"));
                // The thumb turns less at its root.
                let a = if n == 0 && j == 0 { a * 0.4 } else { a };
                let q = self.r.orang.m.scene[id].rotation * Quat::from_rotation_z(a);
                let id = i.node(id);
                s[id].rotation = s[id].rotation.slerp(q, w.clamp(0., 1.));
            }
        }
    }
    /// Draws the face and lays it on the head. `suara` comes from [`crate::Suara::mulut`].
    pub fn wajah(
        &self,
        s: &mut Scene,
        o: &Terpasang,
        ctx: &FFramesContext<'_, '_>,
        suara: Option<(f32, f32)>,
    ) {
        let w = Wajah {
            bicara: suara.or(o.wajah.bicara),
            ..o.wajah
        };
        let gambar = ctx.render_svgr(svgr!(<svg xmlns="http://www.w3.org/2000/svg" viewBox="-100 -100 200 200" width="1024" height="1024">{w.gambar()}</svg>), 1024, 1024);
        if let (Some(g), Some(m)) = (gambar, s[o.muka].material_mut()) {
            m.map = Some(Arc::new(Texture::from_image(&g)));
            m.opacity = 1.;
        }
    }
    /// Puts parts into a hand. In their own space the handle is the origin and +Y points up
    /// out of the fist; `putar` turns them.
    pub fn genggam(
        &self,
        s: &mut Scene,
        o: &Terpasang,
        kiri: bool,
        isi: &[(Arc<Geometry>, Material)],
        putar: Quat,
    ) {
        let id = o.tangan[usize::from(!kiri)];
        // In the space of the hand the fingers point along +X and the palm looks to +Y.
        let z = if kiri { -1. } else { 1. };
        let q = Quat::from_mat3(&Mat3::from_cols(Vec3::X * z, Vec3::Z * z, -Vec3::Y));
        let g = s.add_to(
            id,
            Node::group()
                .with_position(vec3(6.6, 3.0, 0.))
                .with_rotation(q * putar)
                .scaled(100.),
        );
        for (a, m) in isi {
            s.add_to(g, Node::mesh(a.clone(), m.clone()));
        }
    }
    /// Moves a hand to a thing that stands in the scene, after [`Tokoh::pasang`]. The thing
    /// keeps its own place; use the same point for both. Start from a movement with open
    /// or relaxed hands, because the bend is added to it.
    pub fn pegang(&self, s: &mut Scene, o: &Terpasang, kiri: bool, g: Pegang) {
        let sisi = SISI[usize::from(!kiri)];
        let lengan = self.ids(&o.i, sisi, ["UpperArm", "Forearm", "Hand"]);
        let r = telapak(g.jari, g.telapak);
        let x = if kiri { 0.8 } else { -0.8 };
        let siku = s[o.i.root].rotation * vec3(x, -0.6, -0.2);
        raih(s, lengan, g.p - r * vec3(g.geser.0, g.geser.1, 0.), siku);
        setel_dunia(s, lengan[2], r);
        self.jari(s, &o.i, sisi, g.tekuk, 1.);
    }
    /// Lets a thing hang straight down from a hand, for example a suitcase or a lantern. Its
    /// handle is the origin.
    pub fn jinjing(
        &self,
        s: &mut Scene,
        o: &Terpasang,
        kiri: bool,
        isi: &[(Arc<Geometry>, Material)],
        yaw: f32,
    ) {
        let p = s.local_to_world(o.tangan[usize::from(!kiri)], vec3(6.6, 3.0, 0.));
        let g = s.add(Node::group().with_position(p).rotate_y(yaw));
        for (a, m) in isi {
            s.add_to(g, Node::mesh(a.clone(), m.clone()));
        }
    }
}
/// Turn, then nod, then tilt.
fn toleh(y: f32, x: f32, z: f32) -> Quat {
    Quat::from_rotation_y(y) * Quat::from_rotation_x(x) * Quat::from_rotation_z(z)
}
/// A turn in the frame of a figure that faces `yaw`.
fn q0(yaw: f32, q: Quat) -> Quat {
    let y = Quat::from_rotation_y(yaw);
    y * q * y.inverse()
}
/// Hand with its fingers along `jari` and its palm towards `telapak`.
fn telapak(jari: Vec3, telapak: Vec3) -> Quat {
    let x = jari.normalize_or(Vec3::Y);
    let y = (telapak - x * telapak.dot(x)).normalize_or(x.any_orthonormal_vector());
    Quat::from_mat3(&Mat3::from_cols(x, y, x.cross(y)))
}
fn kulit_putih() -> Material {
    Material::standard(0xf4f1ee).roughness(0.5)
}
/// Front of the head; the texture shows the face as seen from the front.
fn topeng() -> Geometry {
    let n = 48_u32;
    let (mut p, mut m, mut uv, mut ix) = (vec![], vec![], vec![], vec![]);
    for j in 0..=n {
        for i in 0..=n {
            let (a, b) = (i as f32 / n as f32 * 2. - 1., j as f32 / n as f32 * 2. - 1.);
            // A square of points onto a disc of 80 degrees.
            let (x, y) = (
                a * (1. - b * b / 2.).sqrt() * 0.985,
                b * (1. - a * a / 2.).sqrt() * 0.985,
            );
            let d = vec3(x, -y, (1. - x * x - y * y).max(0.).sqrt());
            p.push(d * KEPALA * 1.006);
            m.push(d);
            uv.push(vec2(x * 0.5 + 0.5, y * 0.5 + 0.5));
            if i < n && j < n {
                let k = j * (n + 1) + i;
                ix.extend([k, k + n + 1, k + n + 2, k, k + n + 2, k + 1]);
            }
        }
    }
    Geometry::new(p, m, uv, ix)
}
fn badan(r: &Rangka, k: &Kostum, kain: &str) -> Vec<(Geometry, Material)> {
    use Padat::{Elips, Kapsul, Tabung};
    let p = |n: &str| r.titik(n);
    let j = |n: &str| r.nomor(n);
    let e = |c: Vec3, x: f32, y: f32, z: f32| Elips(c, vec3(x, y, z), Quat::IDENTITY);
    let pinggul = p("Pelvis");
    let (dada, leher) = (p("Spine2"), p("Neck"));
    let tenun = |mut m: Material, n: f32| {
        m.normal_map = Some(muat::ulang(
            format!("{kain}/rough_linen-normal.jpg"),
            n,
            true,
        ));
        m.normal_scale = 0.8;
        m
    };
    let mut hasil = vec![];

    // Skin: neck, arms and hands.
    let mut v = vec![(
        Kapsul(
            leher - Vec3::Y * 0.03,
            p("Head") + Vec3::Y * 0.02,
            0.058,
            0.058,
        ),
        j("Neck"),
    )];
    let mut sarung = vec![];
    for s in SISI {
        let n = |a: &str| format!("{s} {a}");
        let (a, b, c) = (p(&n("UpperArm")), p(&n("Forearm")), p(&n("Hand")));
        if k.lengan_panjang() {
            // Only what the sleeve shows, so that nothing pokes through at the elbow.
            v.push((Kapsul(b.lerp(c, 0.8), c, 0.037, 0.036), j(&n("Forearm"))));
        } else {
            v.push((Kapsul(a, b, 0.043, 0.043), j(&n("UpperArm"))));
            v.push((Kapsul(b, c, 0.043, 0.036), j(&n("Forearm"))));
        }
        let tangan = if k.sarung.is_some() {
            &mut sarung
        } else {
            &mut v
        };
        let q = r.ikat[j(&n("Hand"))].to_scale_rotation_translation().1;
        let tengah = c.lerp(p(&n("Finger2")), 0.60);
        tangan.push((Elips(tengah, vec3(0.060, 0.032, 0.056), q), j(&n("Hand"))));
        for (f, tebal) in [(0, 0.0225), (1, 0.0205), (2, 0.0210), (3, 0.0200)] {
            let t = ["", "1", "2"].map(|a| n(&format!("Finger{f}{a}")));
            let (a, b, c) = (p(&t[0]), p(&t[1]), p(&t[2]));
            let ujung = c + (c - b) * 0.75;
            tangan.push((Kapsul(a, b, tebal, tebal), j(&t[0])));
            tangan.push((Kapsul(b, c, tebal, tebal), j(&t[1])));
            tangan.push((Kapsul(c, ujung, tebal, tebal * 0.92), j(&t[2])));
        }
    }
    let mut b = Bagian::new(v, 0.013);
    b.petak = 0.0058;
    b.lunak = 0.006;
    hasil.push((b.jaring(), kulit_putih()));
    if let Some(w) = k.sarung {
        let mut b = Bagian::new(sarung, 0.013);
        b.petak = 0.0058;
        b.lunak = 0.006;
        b.tebal = 0.004;
        hasil.push((b.jaring(), Material::standard(w).roughness(0.7)));
    }

    // Shirt or coat: a pear with sleeves.
    let mut v = vec![
        (
            e(pinggul + vec3(0., 0.035, 0.008), 0.172, 0.150, 0.142),
            j("Pelvis"),
        ),
        (
            e(p("Spine1") + vec3(0., -0.005, 0.010), 0.160, 0.140, 0.132),
            j("Spine1"),
        ),
        (
            e(dada + vec3(0., 0.035, 0.004), 0.128, 0.110, 0.104),
            j("Spine2"),
        ),
        // Keeps the hem as wide as the belly.
        (
            e(
                pinggul + vec3(0., 0.02 - k.turun(), 0.006),
                0.163,
                0.120,
                0.134,
            ),
            j("Pelvis"),
        ),
        (
            Kapsul(dada + Vec3::Y * 0.06, leher + Vec3::Y * 0.004, 0.085, 0.066),
            j("Spine2"),
        ),
    ];
    for s in SISI {
        let n = |a: &str| format!("{s} {a}");
        let (a, b, c) = (p(&n("UpperArm")), p(&n("Forearm")), p(&n("Hand")));
        v.push((
            Kapsul(p(&n("Clavicle")), a, 0.060, 0.058),
            j(&n("Clavicle")),
        ));
        if k.turun() > 0.12 {
            // Long skirts follow the legs.
            let (a, b) = (p(&n("Thigh")), p(&n("Calf")));
            v.push((Kapsul(a, b + (b - a) * 0.5, 0.092, 0.098), j(&n("Thigh"))));
        }
        if k.lengan_panjang() {
            v.push((Kapsul(a, b, 0.057, 0.053), j(&n("UpperArm"))));
            v.push((
                Tabung(b - (c - b) * 0.10, b.lerp(c, 0.95), 0.053, 0.050),
                j(&n("Forearm")),
            ));
        } else {
            v.push((
                Tabung(a - (b - a) * 0.10, a.lerp(b, 0.66), 0.057, 0.066),
                j(&n("UpperArm")),
            ));
        }
    }
    let mut baju = Bagian::new(v, 0.045);
    baju.kelim = Some((pinggul.y - k.turun(), 0.0045));
    baju.tebal = k.tebal();
    // `pola` asks for every pixel, so the bones are looked up once.
    let [kiri, kanan] = ["L", "R"].map(|s| (p(&format!("{s} UpperArm")), p(&format!("{s} Hand"))));
    let lengan = |x: f32, y: f32| {
        let (a, b) = if x > 0. { kiri } else { kanan };
        let d = (b - a).truncate();
        let q = vec2(x, y) - a.truncate();
        let t = q.dot(d) / d.length_squared();
        // Only the arm itself, not the belly beside it.
        if t > 0. && (q - d * t).length() < 0.085 {
            t
        } else {
            0.
        }
    };
    let pola = baju.pola(|x, y, depan| k.pola(x, y - pinggul.y, depan, lengan(x, y)));
    hasil.push((
        baju.jaring(),
        tenun(Material::standard(0xffffff).map(pola).roughness(0.88), 9.),
    ));

    let (titik, w, besar) = k.kancing();
    if !titik.is_empty() {
        let logam = matches!(k.atasan, Atasan::Seragam);
        let g = titik.into_iter().filter_map(|(x, y)| {
            let (c, n) = baju.permukaan(x, y + pinggul.y, true)?;
            let g = Geometry::sphere(1., 20, 14)
                .scale(besar, besar, besar * 0.45)
                .rotate(Quat::from_rotation_arc(Vec3::Z, n))
                .translate(c.x, c.y, c.z);
            Some(rigid(
                g,
                j(if y > 0.16 {
                    "Spine2"
                } else if y > 0.07 {
                    "Spine1"
                } else {
                    "Pelvis"
                }),
            ))
        });
        hasil.push((
            gabung(g),
            if logam {
                Material::metal(w, 0.3)
            } else {
                Material::standard(w).roughness(0.4)
            },
        ));
    }
    if k.atasan == Atasan::Hoodie {
        // The hood lies folded behind the neck, with two strings in front.
        let mut b = Bagian::new(
            (0..9)
                .map(|i| {
                    let a = (i as f32 / 8. - 0.5) * 4.4;
                    let c = leher
                        + vec3(
                            a.sin() * 0.088,
                            -0.012 - 0.022 * a.cos().min(0.),
                            -a.cos() * 0.075 - 0.004,
                        );
                    (
                        e(c, 0.036, 0.030 + 0.010 * a.cos().max(0.), 0.036),
                        j("Spine2"),
                    )
                })
                .collect(),
            0.05,
        );
        b.petak = 0.007;
        hasil.push((b.jaring(), Material::standard(k.warna).roughness(0.88)));
        let tali = [-0.035_f32, 0.035].into_iter().filter_map(|x| {
            let t: Vec<Vec3> = (0..6)
                .filter_map(|i| {
                    baju.permukaan(x, leher.y - 0.035 - i as f32 * 0.018, true)
                        .map(|q| q.0 + q.1 * 0.004)
                })
                .collect();
            (t.len() > 2).then(|| rigid(Geometry::tube(&t, 0.0045, 8), j("Spine2")))
        });
        hasil.push((gabung(tali), Material::standard(k.aksen).roughness(0.8)));
    }
    if let Some(w) = k.syal {
        let mut v: Vec<_> = (0..14)
            .map(|i| {
                let a = i as f32 / 14. * std::f32::consts::TAU;
                (
                    e(
                        leher
                            + vec3(
                                a.sin() * 0.078,
                                0.008 + 0.008 * (a * 3.).sin(),
                                a.cos() * 0.074 + 0.004,
                            ),
                        0.030,
                        0.029,
                        0.030,
                    ),
                    j("Spine2"),
                )
            })
            .collect();
        for i in 0..7 {
            if let Some((c, n)) = baju.permukaan(0.05, leher.y - 0.02 - i as f32 * 0.022, true) {
                v.push((e(c + n * 0.006, 0.027, 0.018, 0.012), j("Spine2")));
            }
        }
        let mut b = Bagian::new(v, 0.028);
        b.petak = 0.0065;
        hasil.push((
            b.jaring(),
            tenun(Material::standard(w).roughness(0.95), 14.),
        ));
    }
    if k.atasan == Atasan::Antariksa {
        let mut g = vec![];
        if let Some((c, _)) = baju.permukaan(0., dada.y - 0.02, true) {
            g.push((
                Geometry::rounded_box(0.12, 0.075, 0.03, 0.010, 4).translate(c.x, c.y, c.z + 0.006),
                0xd4d8de,
            ));
            for (i, w) in [0xd83a30, 0x48a848, 0x3a78d0].into_iter().enumerate() {
                g.push((
                    Geometry::sphere(0.0085, 16, 12).translate(
                        -0.032 + i as f32 * 0.032,
                        c.y + 0.012,
                        c.z + 0.022,
                    ),
                    w,
                ));
            }
        }
        g.push((
            Geometry::rounded_box(0.25, 0.26, 0.10, 0.03, 5).translate(0., dada.y - 0.01, -0.155),
            0xdfe2e6,
        ));
        for (g, w) in g {
            hasil.push((rigid(g, j("Spine2")), Material::standard(w).roughness(0.45)));
        }
    }

    // Trousers and shoes.
    let mut v = vec![(
        e(pinggul + Vec3::Y * -0.015, 0.140, 0.095, 0.112),
        j("Pelvis"),
    )];
    let mut sepatu = vec![];
    for s in SISI {
        let n = |a: &str| format!("{s} {a}");
        let (a, b, c) = (p(&n("Thigh")), p(&n("Calf")), p(&n("Foot")));
        v.push((Kapsul(a, b, 0.078, 0.066), j(&n("Thigh"))));
        v.push((
            Tabung(b - (c - b) * 0.15, b.lerp(c, 0.93), 0.066, 0.064),
            j(&n("Calf")),
        ));
        sepatu.push((
            e(c + vec3(0., -0.012, 0.006), 0.054, 0.052, 0.060),
            j(&n("Foot")),
        ));
        sepatu.push((
            e(c + vec3(0., -0.030, 0.062), 0.058, 0.044, 0.078),
            j(&n("Foot")),
        ));
    }
    hasil.push((
        Bagian::new(v, 0.030).jaring(),
        tenun(Material::standard(k.bawah).roughness(0.9), 11.),
    ));
    let tanah = p("L Foot").y - MATA_KAKI;
    let mut atas = Bagian::new(sepatu, 0.030);
    atas.petak = 0.0065;
    atas.kelim = Some((tanah + 0.012, 0.));
    hasil.push((atas.jaring(), Material::standard(k.sepatu).roughness(0.45)));
    let sol = SISI.map(|s| {
        let c = p(&format!("{s} Foot"));
        let g = Geometry::cylinder(1., 0.97, 0.022, 48)
            .scale(0.062, 1., 0.103)
            .translate(c.x, tanah + 0.011, c.z + 0.042);
        rigid(g, j(&format!("{s} Foot")))
    });
    hasil.push((gabung(sol), Material::standard(0xe9e4da).roughness(0.7)));
    hasil
}
/// Ties a whole geometry to one bone.
fn rigid(mut g: Geometry, tulang: usize) -> Geometry {
    let n = g.vertex_count();
    g.skin = Some(SkinWeights {
        joints: vec![[tulang as u16, 0, 0, 0]; n],
        weights: vec![[1., 0., 0., 0.]; n],
    });
    g
}
/// `Geometry::merge` for skinned parts.
fn gabung(b: impl IntoIterator<Item = Geometry>) -> Geometry {
    let b: Vec<_> = b.into_iter().collect();
    let (mut joints, mut weights) = (vec![], vec![]);
    for g in &b {
        if let Some(s) = &g.skin {
            joints.extend_from_slice(&s.joints);
            weights.extend_from_slice(&s.weights);
        }
    }
    let mut g = Geometry::merge(b);
    g.skin = Some(SkinWeights { joints, weights });
    g
}
