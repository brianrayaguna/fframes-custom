//! Padi, semak, bakau, kelapa, pohon, dan hutan dari helai daun, dengan warna per titik.
use crate::bentuk::{hash, noise, tint};
use fframes::three_d::*;
use std::sync::Arc;

#[derive(Default)]
struct Kumpulan {
    p: Vec<Vec3>,
    n: Vec<Vec3>,
    c: Vec<Vec4>,
    i: Vec<u32>,
}
impl Kumpulan {
    fn pita(
        &mut self,
        titik: &[Vec3],
        samping: Vec3,
        lebar: impl Fn(f32) -> f32,
        warna: impl Fn(f32) -> Rgb,
        normal: Vec3,
    ) {
        let b = self.p.len() as u32;
        let m = titik.len() - 1;
        for (k, q) in titik.iter().enumerate() {
            let t = k as f32 / m as f32;
            let w = samping * lebar(t);
            let c = warna(t).0.extend(1.);
            for z in [-1., 1.] {
                self.p.push(*q + w * z);
                self.n.push((normal + samping * z * 0.45).normalize());
                self.c.push(c);
            }
            if k < m {
                let a = b + 2 * k as u32;
                self.i.extend([a, a + 1, a + 2, a + 1, a + 3, a + 2]);
            }
        }
    }
    fn jadi(self) -> Geometry {
        let mut g = Geometry::new(self.p, self.n, vec![], self.i);
        g.colors = self.c;
        g
    }
}
fn campur(a: u32, b: u32, t: f32) -> Rgb {
    Rgb::hex(a).lerp(Rgb::hex(b), t.clamp(0., 1.))
}
/// Satu rumpun padi setinggi kira-kira 1 (diskalakan saat dipasang).
/// `emas` 0 hijau muda sampai 1 kuning masak; `bulir` jumlah malai.
pub fn rumpun(
    seed: usize,
    helai: usize,
    lebar: f32,
    rebah: f32,
    emas: f32,
    bulir: usize,
    sebar: f32,
) -> Geometry {
    let mut k = Kumpulan::default();
    for h in 0..helai {
        let r = |q| hash(seed * 977 + h * 13 + 5, q);
        let a = h as f32 * 2.4 + r(1);
        let d = vec3(a.cos(), 0., a.sin());
        let s = vec3(-a.sin(), 0., a.cos());
        let akar = d * 0.035 * r(2) + vec3(r(7) - 0.5, 0., r(8) - 0.5) * sebar;
        let p = 0.72 + 0.42 * r(3);
        let l = rebah * (0.35 + 0.9 * r(4));
        let titik: Vec<Vec3> = (0..=5)
            .map(|i| {
                let t = i as f32 / 5.;
                akar + d * (0.10 * t + l * t * t) * p + Vec3::Y * p * (t - 0.42 * l * t * t * t)
            })
            .collect();
        let v = r(5);
        k.pita(
            &titik,
            s,
            |t| lebar * (0.55 + 0.9 * t) * (1. - t.powi(3)),
            |t| {
                let hijau = campur(0x1c3d12, 0x86b53a, t * 0.9 + 0.2 * v);
                let kuning = campur(0x4a4214, 0xd79a34, t * 1.1 + 0.3 * v - 0.1);
                hijau.lerp(kuning, (emas * 1.25 - 0.25 * v).clamp(0., 1.)) * (0.22 + 0.80 * t)
            },
            (Vec3::Y * 0.9 - d * 0.35).normalize(),
        );
    }
    for h in 0..bulir {
        let r = |q| hash(seed * 641 + h * 29 + 11, q);
        let a = h as f32 * 2.1 + r(1) * 1.4;
        let d = vec3(a.cos(), 0., a.sin());
        let s = vec3(-a.sin(), 0., a.cos());
        let t0 = 0.80 + 0.22 * r(2);
        let di = |t: f32| {
            d * (0.07 + 0.30 * t * t + 0.05 * t) + Vec3::Y * (t0 + 0.16 * t - 0.42 * t * t)
        };
        let titik: Vec<Vec3> = std::iter::once(d * 0.02)
            .chain((0..=4).map(|i| di(i as f32 / 4.)))
            .collect();
        k.pita(&titik, s, |_| 0.0022, |_| Rgb::hex(0xb99a45), Vec3::Y);
        for j in 0..30 {
            let q = |z| hash(seed * 31 + h * 57 + j, z);
            let t = 0.12 + 0.88 * j as f32 / 30.;
            let b = q(1) * std::f32::consts::TAU;
            let c = di(t) + (s * b.cos() + Vec3::Y * b.sin() * 0.6) * 0.020 * (1.25 - t * 0.6);
            let maju = (di((t + 0.04).min(1.)) - di(t)).normalize_or(-Vec3::Y);
            let (p, w) = (0.021, 0.0052);
            let x = s * w;
            let y = maju.cross(s) * w;
            let o = k.p.len() as u32;
            let warna = (campur(0xb06f16, 0xf0b848, q(2)) * (0.62 + 0.5 * q(3)))
                .0
                .extend(1.);
            for (v, n) in [
                (c - maju * p * 0.5, -maju),
                (c + x, s),
                (c + y, maju.cross(s)),
                (c - x, -s),
                (c + maju * p * 0.6, maju),
            ] {
                k.p.push(v);
                k.n.push((n + Vec3::Y * 0.5).normalize());
                k.c.push(warna);
            }
            k.i.extend([1, 2, 0, 2, 3, 0, 2, 1, 4, 3, 2, 4, 1, 3, 4].map(|z| z + o));
        }
    }
    k.jadi()
}
/// Gumpalan daun lebar, jari-jari 1.
pub fn rimbun(seed: usize, n: usize, daun: f32, gelap: u32, terang: u32) -> Geometry {
    let mut k = Kumpulan::default();
    for h in 0..n {
        let r = |q| hash(seed * 389 + h * 7 + 1, q);
        let (a, u) = (r(1) * std::f32::consts::TAU, r(2) * 1.7 - 0.7);
        let c = (1. - u * u).max(0.).sqrt();
        let arah = vec3(a.cos() * c, u, a.sin() * c).normalize_or(Vec3::Y);
        let p = arah * (0.55 + 0.45 * r(3).sqrt()) * (1. + 0.25 * (a * 3. + seed as f32).sin());
        let s = arah
            .cross(vec3(r(4) - 0.5, r(5), r(6) - 0.5))
            .normalize_or(Vec3::X);
        let f = (arah * 0.6 + s.cross(arah) * (r(7) - 0.3) - Vec3::Y * 0.25).normalize_or(Vec3::Y);
        let l = daun * (0.7 + 0.6 * r(8));
        let titik = [p, p + f * l * 0.5 + Vec3::Y * l * 0.10, p + f * l];
        let sh = (0.45 + 0.55 * (u * 0.5 + 0.5)) * (0.7 + 0.5 * r(9));
        k.pita(
            &titik,
            s,
            |t| l * 0.20 * (std::f32::consts::PI * (0.12 + 0.86 * t)).sin(),
            |t| campur(gelap, terang, sh + 0.15 * t) * (0.45 + sh * 0.75),
            (arah + Vec3::Y * 0.35).normalize(),
        );
    }
    k.jadi()
}
/// Bakau: akar tunjang melengkung, batang, dan tajuk; tinggi kira-kira 4.
pub fn bakau(seed: usize) -> (Geometry, Geometry) {
    let r = |q| hash(seed * 53 + 7, q);
    let mut kayu = vec![];
    let condong = vec3(r(1) - 0.5, 0., r(2) - 0.5) * 0.9;
    let batang: Vec<Vec3> = (0..=6)
        .map(|i| {
            let t = i as f32 / 6.;
            vec3(0., 0.95, 0.) + condong * t * t + Vec3::Y * 1.9 * t
        })
        .collect();
    kayu.push(Geometry::tube(&batang, 0.075, 7));
    for h in 0..11 {
        let q = |z| hash(seed * 71 + h * 3, z);
        let a = h as f32 * 0.571 + q(1) * 0.5;
        let d = vec3(a.cos(), 0., a.sin());
        let (l, y) = (0.55 + 0.75 * q(2), 0.75 + 0.75 * q(3));
        let p: Vec<Vec3> = (0..=8)
            .map(|i| {
                let t = i as f32 / 8.;
                d * l * t.powf(0.62) + Vec3::Y * (y * (1. - t.powi(3)) - 0.45 * t.powi(6))
            })
            .collect();
        kayu.push(Geometry::tube(&p, 0.026 + 0.014 * q(4), 6));
    }
    let puncak = batang[6];
    let daun = Geometry::merge((0..5).map(|i| {
        let q = |z| hash(seed * 17 + i * 5, z);
        let a = i as f32 * 1.257;
        let g = 0.75 + 0.4 * q(1);
        rimbun(seed * 9 + i, 210, 0.23, 0x13280c, 0x64802f)
            .scale(g * 1.1, g * 0.72, g * 1.1)
            .translate(
                puncak.x + a.cos() * 0.75,
                puncak.y + 0.1 + 0.55 * q(2),
                puncak.z + a.sin() * 0.75,
            )
    }));
    (Geometry::merge(kayu), daun)
}
/// Bibit bakau: batang propagul ramping dan pasangan daun lonjong.
pub fn tunas(seed: usize) -> Geometry {
    let mut k = Kumpulan::default();
    let r = |q| hash(seed * 19 + 3, q);
    let c = vec3(0.10 * (r(5) - 0.5), 0., 0.10 * (r(6) - 0.5));
    let di = |t: f32| c * t * t + Vec3::Y * t;
    let batang: Vec<Vec3> = (0..=6).map(|i| di(i as f32 / 6.)).collect();
    for (a, b) in [(Vec3::X, Vec3::Z), (Vec3::Z, Vec3::X)] {
        k.pita(
            &batang,
            a,
            |t| 0.015 * (1.25 - t * 0.7),
            |t| campur(0x3a2c18, 0x5d7a2c, t),
            b,
        );
    }
    for h in 0..12 {
        let z = |q| hash(seed * 7 + h * 3, q);
        let a = (h / 2) as f32 * 1.57 + (h % 2) as f32 * std::f32::consts::PI + r(1) + 0.4 * z(1);
        let d = vec3(a.cos(), 0., a.sin());
        let p = di(0.52 + 0.088 * (h / 2) as f32);
        let l = (0.34 - 0.030 * (h / 2) as f32) * (0.8 + 0.4 * z(2));
        let naik = 0.35 + 0.10 * (h / 2) as f32;
        let titik: Vec<Vec3> = (0..=6)
            .map(|i| {
                let t = i as f32 / 6.;
                p + d * l * t + Vec3::Y * l * (naik * t * 1.6 - 0.85 * t * t)
            })
            .collect();
        k.pita(
            &titik,
            vec3(-d.z, 0., d.x),
            |t| {
                0.052
                    * (std::f32::consts::PI * (0.04 + 0.95 * t))
                        .sin()
                        .max(0.)
                        .powf(0.75)
            },
            |t| campur(0x1c3a0c, 0x86a23c, 0.25 + 0.45 * t + 0.35 * z(3)),
            (Vec3::Y + d * 0.2).normalize(),
        );
    }
    k.jadi()
}
/// Pohon kelapa: batang melengkung dan pelepah dengan anak daun.
pub fn kelapa(seed: usize, tinggi: f32) -> (Geometry, Geometry) {
    let r = |k| hash(seed * 17 + 3, k);
    let a = r(1) * std::f32::consts::TAU;
    let condong = vec3(a.cos(), 0., a.sin()) * tinggi * (0.10 + 0.16 * r(2));
    let p: Vec<Vec3> = (0..=10)
        .map(|i| {
            let t = i as f32 / 10.;
            condong * t * t + Vec3::Y * tinggi * t
        })
        .collect();
    let mut batang = Geometry::tube(&p, 0.13, 9);
    for q in &mut batang.positions {
        let k = 1.35 - 0.6 * (q.y / tinggi).clamp(0., 1.);
        let c = condong * (q.y / tinggi).powi(2);
        q.x = c.x + (q.x - c.x) * k;
        q.z = c.z + (q.z - c.z) * k;
    }
    let puncak = p[10];
    let (mut v, mut n, mut c, mut idx) = (vec![], vec![], vec![], vec![]);
    for i in 0..17 {
        let r = |k| hash(seed * 91 + i, k);
        let a = i as f32 * 2.4 + r(1) * 0.5;
        let (h, s) = (vec3(a.cos(), 0., a.sin()), vec3(-a.sin(), 0., a.cos()));
        let naik = 0.95 - i as f32 * 0.075;
        let l = 2.7 + 0.7 * r(2);
        let di = |t: f32| {
            puncak + h * l * t * (1. - 0.18 * t) + Vec3::Y * (naik * t * 1.9 - 2.2 * t * t)
        };
        for j in 1..26 {
            let t = j as f32 / 26.;
            let (o, maju) = (di(t), (di(t + 0.02) - di(t)).normalize());
            let w = 0.72 * (std::f32::consts::PI * (0.06 + 0.90 * t)).sin();
            for sisi in [-1.0_f32, 1.] {
                let uj = o + (s * sisi * 0.86 + maju * 0.5 - Vec3::Y * (0.35 + 0.3 * r(j + 5))) * w;
                let b = v.len() as u32;
                v.extend([o - maju * 0.028, o + maju * 0.028, uj]);
                n.extend([(Vec3::Y + s * sisi * 0.4).normalize(); 3]);
                let k = 0.62 + 0.5 * r(j + 40);
                c.extend([
                    Vec4::new(k * 0.55, k * 0.6, k * 0.4, 1.),
                    Vec4::new(k * 0.55, k * 0.6, k * 0.4, 1.),
                    Vec4::new(k, k, k * 0.7, 1.),
                ]);
                idx.extend([b, b + 1, b + 2]);
            }
        }
    }
    let mut d = Geometry::new(v, n, vec![], idx);
    d.colors = c;
    (batang, d)
}
/// Pohon hutan hujan: batang lurus dan tajuk dari helai daun, gelap di dalam.
pub fn pohon(seed: usize, tinggi: f32, daun: usize, besar: f32) -> (Geometry, Geometry) {
    let r = |i: usize, k: usize| hash(seed * 131 + i, k);
    let lean = vec3((r(1, 1) - 0.5) * 0.12, 1., (r(1, 2) - 0.5) * 0.12) * tinggi;
    let pts: Vec<Vec3> = (0..=5)
        .map(|i| {
            let t = i as f32 / 5.;
            lean * t * 0.9
                + vec3((t * 4. + r(2, 1) * 6.).sin(), 0., (t * 3.).cos()) * 0.02 * tinggi * t
        })
        .collect();
    let mut batang = vec![Geometry::tube(&pts, tinggi * 0.016, 7)];
    for k in 0..4 {
        let a = k as f32 * 1.57 + r(3, k);
        let d = vec3(a.cos(), 0., a.sin());
        batang.push(Geometry::tube(
            &[
                d * tinggi * 0.065 - Vec3::Y * 0.3,
                d * tinggi * 0.022 + Vec3::Y * tinggi * 0.05,
                Vec3::Y * tinggi * 0.14,
            ],
            tinggi * 0.008,
            5,
        ));
    }
    let n_gumpal = 7 + (r(4, 1) * 4.) as usize;
    let puncak = lean * 0.92;
    let (mut p, mut nn, mut c, mut idx) = (vec![], vec![], vec![], vec![]);
    for g in 0..n_gumpal {
        let a = g as f32 * 2.4 + r(5, 1) * 6.;
        let rad = tinggi * 0.17 * (g as f32 / n_gumpal as f32).sqrt() * 1.25;
        let pusat = puncak
            + vec3(
                a.cos() * rad,
                (r(6, g) - 0.6) * tinggi * 0.16,
                a.sin() * rad,
            );
        let ukuran = tinggi * (0.10 + 0.06 * r(7, g));
        batang.push(Geometry::tube(
            &[
                lean * 0.62,
                lean * 0.74 + (pusat - lean * 0.74) * 0.5,
                pusat,
            ],
            tinggi * 0.005,
            4,
        ));
        for i in 0..daun / n_gumpal {
            let j = g * 4001 + i;
            let y = r(j, 8) * 2. - 1.;
            let f = r(j, 9) * std::f32::consts::TAU;
            let q = (1. - y * y).sqrt();
            let arah = vec3(q * f.cos(), y * 0.72 + 0.1, q * f.sin());
            let dalam = r(j, 10).powf(0.35);
            let pos = pusat + arah * ukuran * dalam;
            let side = arah
                .cross(vec3(r(j, 11) - 0.5, r(j, 12) - 0.2, r(j, 13) - 0.5))
                .normalize_or(Vec3::X);
            let fwd =
                (arah * 0.55 + side.cross(arah) * (0.9 - r(j, 14)) - Vec3::Y * 0.35).normalize();
            let l = besar * (0.7 + 0.6 * r(j, 15));
            let b = p.len() as u32;
            p.extend([
                pos - fwd * l * 0.5,
                pos + side * l * 0.27,
                pos + fwd * l * 0.5,
                pos - side * l * 0.27,
            ]);
            let nrm = (arah + Vec3::Y * 0.55).normalize();
            nn.extend([nrm; 4]);
            let ao = (0.20 + 0.80 * dalam)
                * (0.42 + 0.58 * ((pos.y - pusat.y) / ukuran * 0.5 + 0.5).clamp(0., 1.));
            let h = 0.85 + 0.35 * r(j, 16);
            let k = Vec4::new(ao * h, ao * h, ao * (h * 0.7 + 0.25), 1.);
            c.extend([k * 0.85, k, k * 1.15, k]);
            idx.extend([b, b + 1, b + 2, b, b + 2, b + 3]);
        }
    }
    let mut d = Geometry::new(p, nn, vec![], idx);
    d.colors = c;
    (Geometry::merge(batang), d)
}
/// Semak dari helai melengkung.
pub fn semak(seed: usize, n: usize, tinggi: f32) -> Geometry {
    let (mut p, mut nn, mut c, mut idx) = (vec![], vec![], vec![], vec![]);
    for i in 0..n {
        let r = |k| hash(seed * 77 + i, k);
        let a = i as f32 * 2.4 + r(1);
        let d = vec3(a.cos(), 0., a.sin());
        let s = vec3(-a.sin(), 0., a.cos());
        let (l, h, w) = (
            tinggi * (0.5 + 0.7 * r(2)),
            tinggi * (0.6 + 0.6 * r(3)),
            tinggi * (0.05 + 0.08 * r(4)),
        );
        let b = p.len() as u32;
        for j in 0..=4 {
            let t = j as f32 / 4.;
            let m = d * l * t + Vec3::Y * h * (t * 1.9 - t * t * 1.25);
            let ww = w * (std::f32::consts::PI * (0.12 + 0.88 * t)).sin().max(0.02);
            p.extend([m - s * ww, m + s * ww]);
            nn.extend([(Vec3::Y + d * 0.4).normalize(); 2]);
            let k = (0.25 + 0.75 * t) * (0.8 + 0.4 * r(5));
            c.extend([Vec4::new(k, k, k * 0.8, 1.); 2]);
            if j < 4 {
                let q = b + j * 2;
                idx.extend([q, q + 1, q + 2, q + 1, q + 3, q + 2]);
            }
        }
    }
    let mut g = Geometry::new(p, nn, vec![], idx);
    g.colors = c;
    g
}
/// Seperti `lump`, dengan jumlah segmen yang bisa diatur.
/// Gumpalan tajuk berjari-jari 1. `u` dan `w` mengatur jumlah segitiga.
pub fn gumpal(seed: f32, rough: f32, u: u32, w: u32) -> Geometry {
    let at = |d: Vec3| {
        let q = d * 2.3 + Vec3::splat(seed);
        let n =
            (q.x * 1.7 + q.y).sin() * (q.y * 1.3 - q.z).cos() + 0.5 * (q.z * 3.1 + q.x * 2.).sin();
        let fine = noise(d * 4.2 + Vec3::splat(seed + 40.)) - 0.5;
        d * (1. + rough * (n + 0.75 * fine))
    };
    let mut g = Geometry::sphere(1., u, w);
    for i in 0..g.positions.len() {
        let d = g.positions[i].normalize();
        let a = d.any_orthonormal_vector();
        let b = d.cross(a);
        let e = 0.03;
        let n = ((at((d + a * e).normalize()) - at((d - a * e).normalize()))
            .cross(at((d + b * e).normalize()) - at((d - b * e).normalize())))
        .normalize();
        g.positions[i] = at(d);
        g.normals[i] = if n.dot(d) < 0. { -n } else { n };
    }
    g
}
/// Satu pohon di [`Hutan`]: letak, jari-jari tajuk, putaran, warna, dan ragam 0..3.
pub struct Pohon {
    pub p: Vec3,
    pub s: f32,
    pub putar: f32,
    pub c: Rgb,
    pub v: usize,
}
/// Hutan dari udara. Hanya pohon yang terlihat kamera yang digambar, dengan tiga tingkat
/// detail menurut ukurannya di layar. Cukup ringan untuk ratusan ribu pohon.
pub struct Hutan {
    pub pohon: Vec<Pohon>,
    tajuk: [[Arc<Geometry>; 3]; 3],
}
impl Hutan {
    pub fn new(pohon: Vec<Pohon>) -> Self {
        let tajuk = [(44, 28), (18, 12), (9, 6)].map(|(u, w)| {
            [0., 1., 2.].map(|v| {
                Arc::new(tint(gumpal(v * 3.1 + 1., 0.24, u, w), |p| {
                    Rgb::WHITE * (0.35 + 0.65 * ((p.y + 1.) * 0.5).clamp(0., 1.))
                }))
            })
        });
        Self { pohon, tajuk }
    }
    /// Pohon yang terlihat kamera, dengan detail menurut ukurannya di layar.
    pub fn pasang(&self, s: &mut Scene, cam: &Camera) {
        let d = cam.forward();
        let tg = (cam.fov.to_radians() * 0.5).tan();
        // Setengah sudut kerucut yang memuat sudut layar 9:16, ditambah ruang untuk bayangan.
        let cos = (tg * 1.15).atan().cos() - 0.06;
        let mut tr: [[Vec<Mat4>; 3]; 3] = Default::default();
        let mut cl: [[Vec<Rgb>; 3]; 3] = Default::default();
        for q in &self.pohon {
            let k = q.p - cam.position;
            let r = k.length();
            if r > 0.35 && k.dot(d) < r * cos {
                continue;
            }
            let px = q.s / (r * tg).max(1e-4) * 960.;
            let n = if px > 26. {
                0
            } else if px > 3.5 {
                1
            } else {
                2
            };
            tr[n][q.v].push(Mat4::from_scale_rotation_translation(
                vec3(q.s, q.s * 0.8, q.s),
                Quat::from_rotation_y(q.putar),
                q.p,
            ));
            cl[n][q.v].push(q.c);
        }
        for (n, (tr, cl)) in tr.into_iter().zip(cl).enumerate() {
            for (v, (tr, cl)) in tr.into_iter().zip(cl).enumerate() {
                if tr.is_empty() {
                    continue;
                }
                s.add(
                    Node::instanced(
                        self.tajuk[n][v].clone(),
                        Material::standard(0xffffff)
                            .roughness(0.85)
                            .env_intensity(0.6),
                        Instances::new(tr).colors(cl),
                    )
                    .shadows(false, true),
                );
            }
        }
    }
}
