//! Clothes and things on the head.
// Each branch is one part of the pattern, also where two parts share a color.
#![allow(clippy::if_same_then_else)]
use fframes::three_d::*;

#[derive(Debug, Clone, Copy, PartialEq)]
pub enum Atasan {
    Kaus,
    Kemeja,
    Jas,
    Hoodie,
    JasLab,
    Rompi,
    Seragam,
    Jubah,
    Celemek,
    Antariksa,
}
#[derive(Debug, Clone, Copy, PartialEq)]
pub enum Kepala {
    HelmProyek(u32),
    Topi(u32),
    TopiKapten(u32),
    TopiKoki,
    Toga,
    Fedora(u32),
    Caping,
    Kupluk(u32, u32),
    Mahkota,
    HelmAntariksa,
    Peci(u32),
    RambutPendek(u32),
    RambutPanjang(u32),
}
#[derive(Debug, Clone, Copy, PartialEq)]
pub enum Muka {
    Kacamata,
    KacamataHitam,
    Kumis(u32),
}
#[derive(Debug, Clone, PartialEq)]
pub struct Kostum {
    pub atasan: Atasan,
    pub warna: u32,
    /// Second color: shirt under a coat, tie, stripes, buttons.
    pub aksen: u32,
    pub bawah: u32,
    pub sepatu: u32,
    pub sarung: Option<u32>,
    pub kepala: Vec<Kepala>,
    pub muka: Option<Muka>,
    pub syal: Option<u32>,
}
impl Default for Kostum {
    fn default() -> Self {
        Self {
            atasan: Atasan::Kaus,
            warna: 0x4a6ccb,
            aksen: 0x4a6ccb,
            bawah: 0x3a332c,
            sepatu: 0x2b2a30,
            sarung: None,
            kepala: vec![],
            muka: None,
            syal: None,
        }
    }
}
impl Kostum {
    fn baru(atasan: Atasan, warna: u32, aksen: u32, bawah: u32) -> Self {
        Self {
            atasan,
            warna,
            aksen,
            bawah,
            ..Self::default()
        }
    }
    pub fn kepala(mut self, k: Kepala) -> Self {
        self.kepala.push(k);
        self
    }
    pub fn muka(mut self, m: Muka) -> Self {
        self.muka = Some(m);
        self
    }
    pub fn pemandu() -> Self {
        Self::baru(Atasan::Jas, 0x4a3a34, 0x9c2f2a, 0x2a2725)
    }
    pub fn ilmuwan() -> Self {
        Self::baru(Atasan::JasLab, 0xf0f2f4, 0x2f9c88, 0x2f3646).muka(Muka::Kacamata)
    }
    pub fn dokter() -> Self {
        Self::baru(Atasan::JasLab, 0xf4f6f8, 0x45a0d0, 0x2f6f86)
    }
    pub fn kapten() -> Self {
        Self::baru(Atasan::Seragam, 0x1c2f5c, 0xe0b848, 0x1a2444)
            .kepala(Kepala::TopiKapten(0x1c2f5c))
    }
    pub fn tukang() -> Self {
        Self {
            sepatu: 0x6a4426,
            ..Self::baru(Atasan::Rompi, 0xf07a1c, 0x5c7082, 0x2f3c58)
        }
        .kepala(Kepala::HelmProyek(0xf2b91e))
    }
    pub fn koki() -> Self {
        Self::baru(Atasan::Celemek, 0xb8402f, 0xf4efe4, 0x2b2b2e).kepala(Kepala::TopiKoki)
    }
    pub fn petani() -> Self {
        Self {
            sepatu: 0x5a3f28,
            ..Self::baru(Atasan::Kemeja, 0x5c8a44, 0xe8e0c8, 0x5a4a34)
        }
        .kepala(Kepala::Caping)
    }
    pub fn detektif() -> Self {
        Self::baru(Atasan::Jas, 0xa0794a, 0x8c2a24, 0x3a3028).kepala(Kepala::Fedora(0x6a5236))
    }
    pub fn raja() -> Self {
        Self::baru(Atasan::Jubah, 0x8a1a30, 0xe0b040, 0x3a1828).kepala(Kepala::Mahkota)
    }
    pub fn antariksa() -> Self {
        Self {
            sarung: Some(0xa8b0b8),
            sepatu: 0xc8ccd2,
            ..Self::baru(Atasan::Antariksa, 0xe8eaee, 0xe8702a, 0xe0e2e6)
        }
        .kepala(Kepala::HelmAntariksa)
    }
    pub fn pelajar() -> Self {
        Self {
            sepatu: 0xe8e8ea,
            ..Self::baru(Atasan::Hoodie, 0xd84a30, 0xf4ece0, 0x2f3c58)
        }
    }
    pub fn sarjana() -> Self {
        Self::baru(Atasan::Jubah, 0x23232e, 0xd8a838, 0x1c1c24).kepala(Kepala::Toga)
    }
    pub fn penjelajah() -> Self {
        Self {
            sepatu: 0x5a3a20,
            syal: Some(0xb8402f),
            ..Self::baru(Atasan::Kemeja, 0xb09058, 0x6a4a2c, 0x5a5038)
        }
        .kepala(Kepala::Fedora(0x6a4526))
    }
    pub fn musim_dingin() -> Self {
        Self {
            sepatu: 0x4a3a30,
            syal: Some(0xe0a030),
            ..Self::baru(Atasan::Hoodie, 0x2c7480, 0xf0f0f0, 0x2f3646)
        }
        .kepala(Kepala::Kupluk(0xc83a30, 0xe88070))
    }

    pub fn lengan_panjang(&self) -> bool {
        !matches!(self.atasan, Atasan::Kaus | Atasan::Celemek)
    }
    /// How far the garment reaches below the hips, in meters.
    pub fn turun(&self) -> f32 {
        match self.atasan {
            Atasan::JasLab => 0.155,
            Atasan::Jubah => 0.245,
            Atasan::Celemek => 0.10,
            _ => 0.075,
        }
    }
    pub fn tebal(&self) -> f32 {
        match self.atasan {
            Atasan::Kaus | Atasan::Celemek => 0.,
            Atasan::Kemeja => 0.002,
            Atasan::Hoodie | Atasan::JasLab | Atasan::Jubah => 0.010,
            Atasan::Antariksa => 0.018,
            _ => 0.006,
        }
    }
    /// Color of the garment on the arms and at the back.
    pub fn dasar(&self) -> u32 {
        if self.atasan == Atasan::Rompi {
            self.aksen
        } else {
            self.warna
        }
    }
    /// Color of the garment at `x` (right of the viewer positive) and `y` over the hips,
    /// in the bind pose. `lengan` is the way along the arm, 0 at the shoulder, 1 at the wrist.
    pub fn pola(&self, x: f32, y: f32, depan: bool, lengan: f32) -> u32 {
        let (w, a) = (self.warna, self.aksen);
        let gelap = |c: u32, k: f32| {
            let f = |g: u32| ((c >> g & 255) as f32 * k) as u32;
            f(16) << 16 | f(8) << 8 | f(0)
        };
        let badan = lengan <= 0.02 && x.abs() < 0.20;
        let ax = x.abs();
        // An open collar: a V from the neck down to `bawah`.
        let v = |bawah: f32, lebar: f32| {
            depan && y > bawah && ax < (y - bawah) / (0.34 - bawah) * lebar
        };
        let jahit = |c: u32| gelap(c, 0.72);
        match self.atasan {
            Atasan::Kaus => w,
            Atasan::Kemeja => {
                if depan && badan && ax < 0.017 {
                    gelap(w, 0.9)
                } else if depan && badan && (ax - 0.017).abs() < 0.0016 {
                    jahit(w)
                } else if depan && saku(x - 0.075, y - 0.20) {
                    jahit(w)
                } else {
                    w
                }
            }
            Atasan::Jas | Atasan::Seragam => {
                let dalam = if self.atasan == Atasan::Jas {
                    0.13
                } else {
                    0.19
                };
                if v(dalam, 0.062) {
                    if ax < 0.013 + (0.30 - y).abs() * 0.03 {
                        if self.atasan == Atasan::Jas {
                            a
                        } else {
                            0x1c1c22
                        }
                    } else {
                        0xf2efe8
                    }
                } else if v(dalam - 0.02, 0.105) {
                    gelap(w, 0.82)
                } else if depan && badan && (x + 0.004).abs() < 0.0018 && y < dalam {
                    gelap(w, 0.55)
                } else if self.atasan == Atasan::Seragam
                    && ((lengan - 0.86).abs() < 0.022 || (lengan - 0.95).abs() < 0.022)
                {
                    a
                } else if depan && badan && (y - 0.03).abs() < 0.004 && (0.055..0.12).contains(&ax)
                {
                    gelap(w, 0.6)
                } else {
                    w
                }
            }
            Atasan::JasLab => {
                if depan && ax < (y - 0.03).max(0.) * 0.22 {
                    a
                } else if depan && ax < 0.002 + (y - 0.03).max(0.) * 0.235 {
                    gelap(w, 0.6)
                } else if v(0.14, 0.12) {
                    gelap(w, 0.9)
                } else if depan && saku(x - 0.095, y - 0.19) {
                    gelap(w, 0.66)
                } else {
                    w
                }
            }
            Atasan::Rompi => {
                if ax > 0.125 || lengan > 0.02 {
                    a
                } else if v(0.20, 0.055) {
                    a
                } else if (y - 0.045).abs() < 0.016
                    || (y - 0.125).abs() < 0.016
                    || ((ax - 0.085).abs() < 0.015 && y > 0.125)
                {
                    0xe8ecd8
                } else if depan && ax < 0.002 {
                    gelap(w, 0.5)
                } else {
                    w
                }
            }
            Atasan::Hoodie => {
                let kantong = depan && y < 0.075 && y > -0.02;
                let tepi = 0.095 - (y + 0.02).max(0.) * 0.35;
                if kantong
                    && ((ax - tepi).abs() < 0.002 || ((y - 0.073).abs() < 0.002 && ax < tepi))
                {
                    gelap(w, 0.6)
                } else if y < -0.045 || lengan > 0.92 {
                    gelap(w, 0.78)
                } else {
                    w
                }
            }
            Atasan::Jubah => {
                if depan && ax < 0.022
                    || (y - 0.06).abs() < 0.014 && lengan <= 0.02
                    || lengan > 0.93
                {
                    a
                } else {
                    w
                }
            }
            Atasan::Celemek => {
                let sisi = if y > 0.12 { 0.095 } else { 0.150 };
                if depan && ax < sisi && y < 0.25 && lengan <= 0.02 {
                    if (y - 0.07).abs() < 0.002 && ax < 0.06
                        || (ax - 0.06).abs() < 0.002 && (0.0..0.07).contains(&y)
                    {
                        gelap(a, 0.7)
                    } else {
                        a
                    }
                } else if depan && (ax - 0.075).abs() < 0.010 && y >= 0.25 {
                    a
                } else {
                    w
                }
            }
            Atasan::Antariksa => {
                if (y - 0.0).abs() < 0.013
                    || (lengan - 0.55).abs() < 0.03
                    || (lengan - 0.95).abs() < 0.04
                {
                    a
                } else {
                    w
                }
            }
        }
    }
    /// Buttons: places over the hips, color and radius.
    pub fn kancing(&self) -> (Vec<(f32, f32)>, u32, f32) {
        match self.atasan {
            Atasan::Kemeja => (
                (0..5).map(|i| (0., 0.26 - i as f32 * 0.07)).collect(),
                self.aksen,
                0.0065,
            ),
            Atasan::Jas => (vec![(0.012, 0.10), (0.012, 0.04)], 0x2a1f1a, 0.008),
            Atasan::Seragam => (
                (0..3)
                    .flat_map(|i| [-0.045, 0.045].map(|x| (x, 0.15 - i as f32 * 0.055)))
                    .collect(),
                self.aksen,
                0.009,
            ),
            _ => (vec![], 0, 0.),
        }
    }
}
fn saku(x: f32, y: f32) -> bool {
    let (dx, dy) = (x.abs() - 0.024, y.abs() - 0.026);
    dx < 0.0015 && dy < 0.0015 && (dx > -0.0015 || dy > -0.0015)
}

/// Solids on the head. The middle of the head is the origin and `r` its radius.
pub fn pakaian_kepala(k: &Kostum, r: f32) -> Vec<(Geometry, Material)> {
    let kain = |w: u32| Material::standard(w).roughness(0.85);
    let licin = |w: u32| Material::standard(w).roughness(0.32).clearcoat(0.6);
    let emas = || {
        Material::standard(0xe8ac2e)
            .metalness(0.35)
            .roughness(0.3)
            .clearcoat(0.5)
    };
    // Dome over the head from the crown down to `turun` (angle from the top).
    let kubah = |r: f32, turun: f32| Geometry::sphere_partial(r, 64, 32, 0., turun);
    // Profiles are rounded by cutting their corners twice.
    let bubut = |p: &[(f32, f32)]| {
        let mut p: Vec<Vec2> = p.iter().map(|p| vec2(p.0, p.1)).collect();
        for _ in 0..3 {
            let mut q = vec![p[0]];
            q.extend(
                p.windows(2)
                    .flat_map(|w| [w[0].lerp(w[1], 0.2), w[0].lerp(w[1], 0.8)]),
            );
            q.push(p[p.len() - 1]);
            p = q;
        }
        Geometry::lathe(&p, 64)
    };
    let mut v = vec![];
    for q in &k.kepala {
        // Hats sit a little back on the head.
        let t = |g: Geometry| g.rotate_x(-0.17);
        match *q {
            Kepala::HelmProyek(w) => {
                v.push((t(kubah(r * 1.09, 1.32).scale(1., 1.04, 1.04)), licin(w)));
                v.push((
                    t(bubut(&[
                        (1.05 * r, 0.27 * r),
                        (1.20 * r, 0.22 * r),
                        (1.21 * r, 0.25 * r),
                        (1.07 * r, 0.33 * r),
                    ])
                    .scale(1., 1., 1.10)
                    .translate(0., 0., r * 0.06)),
                    licin(w),
                ));
                v.push((
                    t(Geometry::torus_arc(r * 1.10, r * 0.075, 16, 48, 2.3)
                        .rotate_z(0.42)
                        .scale(1., 1.04, 1.6)
                        .rotate_y(std::f32::consts::FRAC_PI_2)),
                    licin(w),
                ));
            }
            Kepala::Topi(w) => {
                v.push((t(kubah(r * 1.05, 1.38)), kain(w)));
                v.push((
                    t(Geometry::sphere(1., 48, 16)
                        .scale(r * 0.72, r * 0.035, r * 0.62)
                        .rotate_x(0.12)
                        .translate(0., r * 0.24, r * 1.10)),
                    kain(w),
                ));
                v.push((
                    t(Geometry::sphere(r * 0.07, 16, 12).translate(0., r * 1.05, 0.)),
                    kain(w),
                ));
            }
            Kepala::TopiKapten(w) => {
                v.push((
                    t(bubut(&[
                        (1.0 * r, 0.36 * r),
                        (1.02 * r, 0.62 * r),
                        (1.32 * r, 0.86 * r),
                        (1.30 * r, 0.96 * r),
                        (0.9 * r, 1.08 * r),
                        (0.001, 1.10 * r),
                    ])),
                    kain(w),
                ));
                v.push((
                    t(bubut(&[
                        (1.03 * r, 0.36 * r),
                        (1.045 * r, 0.40 * r),
                        (1.045 * r, 0.56 * r),
                        (1.02 * r, 0.60 * r),
                    ])),
                    kain(0x14141c),
                ));
                v.push((
                    t(Geometry::sphere(1., 48, 16)
                        .scale(r * 0.74, r * 0.03, r * 0.42)
                        .rotate_x(0.38)
                        .translate(0., r * 0.30, r * 0.98)),
                    licin(0x111116),
                ));
                v.push((
                    t(Geometry::sphere(1., 24, 16)
                        .scale(r * 0.13, r * 0.13, r * 0.05)
                        .translate(0., r * 0.72, r * 1.18)),
                    emas(),
                ));
            }
            Kepala::TopiKoki => {
                v.push((
                    t(bubut(&[
                        (0.98 * r, 0.42 * r),
                        (1.0 * r, 0.44 * r),
                        (0.98 * r, 0.86 * r),
                        (0.9 * r, 0.9 * r),
                    ])),
                    kain(0xf6f3ec),
                ));
                let mut b = vec![
                    Geometry::sphere(r * 0.72, 40, 24)
                        .scale(1., 0.72, 1.)
                        .translate(0., r * 1.22, 0.),
                ];
                for i in 0..9 {
                    let a = i as f32 / 9. * std::f32::consts::TAU;
                    b.push(
                        Geometry::sphere(r * 0.42, 28, 18)
                            .scale(1., 0.95, 1.)
                            .translate(a.cos() * r * 0.72, r * 1.12, a.sin() * r * 0.72),
                    );
                }
                v.push((t(Geometry::merge(b)), kain(0xf6f3ec)));
            }
            Kepala::Toga => {
                v.push((t(kubah(r * 1.05, 1.25)), kain(0x20202a)));
                v.push((
                    t(
                        Geometry::rounded_box(r * 2.3, r * 0.07, r * 2.3, r * 0.03, 3)
                            .rotate_y(0.785)
                            .translate(0., r * 1.10, 0.),
                    ),
                    kain(0x20202a),
                ));
                let p = [
                    vec3(0., 1.15, 0.),
                    vec3(0.7, 1.16, 0.55),
                    vec3(0.98, 1.10, 0.62),
                    vec3(1.0, 0.7, 0.64),
                ]
                .map(|p| p * r);
                v.push((t(Geometry::tube(&p, r * 0.022, 8)), emas()));
                v.push((
                    t(
                        Geometry::cylinder(r * 0.035, r * 0.065, r * 0.30, 16).translate(
                            r,
                            r * 0.58,
                            r * 0.64,
                        ),
                    ),
                    kain(0xe0b040),
                ));
            }
            Kepala::Fedora(w) => {
                v.push((
                    t(bubut(&[
                        (0.96 * r, 0.42 * r),
                        (1.0 * r, 0.44 * r),
                        (0.93 * r, 1.0 * r),
                        (0.80 * r, 1.22 * r),
                        (0.55 * r, 1.27 * r),
                        (0.25 * r, 1.16 * r),
                        (0.001, 1.13 * r),
                    ])
                    .scale(0.96, 1., 1.05)),
                    kain(w),
                ));
                v.push((
                    t(bubut(&[
                        (0.99 * r, 0.44 * r),
                        (1.02 * r, 0.46 * r),
                        (0.985 * r, 0.66 * r),
                        (0.95 * r, 0.67 * r),
                    ])
                    .scale(0.96, 1., 1.05)),
                    kain(0x241a14),
                ));
                v.push((
                    t(bubut(&[
                        (0.9 * r, 0.44 * r),
                        (1.3 * r, 0.40 * r),
                        (1.62 * r, 0.50 * r),
                        (1.63 * r, 0.525 * r),
                        (1.3 * r, 0.44 * r),
                        (0.9 * r, 0.48 * r),
                    ])),
                    kain(w),
                ));
            }
            Kepala::Caping => v.push((
                t(bubut(&[
                    (1.72 * r, 0.30 * r),
                    (1.75 * r, 0.32 * r),
                    (1.0 * r, 0.80 * r),
                    (0.4 * r, 1.22 * r),
                    (0.001, 1.52 * r),
                ])),
                Material::standard(0xd8b468).roughness(0.9),
            )),
            Kepala::Kupluk(w, a) => {
                v.push((t(kubah(r * 1.08, 1.30).scale(1., 1.06, 1.)), kain(w)));
                v.push((
                    t(Geometry::torus(r * 1.03, r * 0.135, 20, 64)
                        .rotate_x(std::f32::consts::FRAC_PI_2)
                        .scale(1., 1.5, 1.)
                        .translate(0., r * 0.40, 0.)),
                    kain(a),
                ));
                v.push((
                    t(Geometry::icosahedron(r * 0.24, 3).translate(0., r * 1.26, 0.)),
                    kain(a),
                ));
            }
            Kepala::Mahkota => {
                let mut p = vec![];
                let n = 120;
                let tinggi = |a: f32| {
                    0.98 + 0.34
                        * (1. - ((a * 7. / std::f32::consts::TAU).fract() * 2. - 1.).abs())
                            .powf(1.2)
                };
                let (mut titik, mut segi) = (vec![], vec![]);
                for i in 0..=n {
                    let a = i as f32 / n as f32 * std::f32::consts::TAU;
                    for (k, y) in [
                        (0.94, 0.56),
                        (1.02, tinggi(a)),
                        (0.98, tinggi(a)),
                        (0.90, 0.56),
                    ] {
                        titik.push(vec3(a.sin() * k, y, a.cos() * k) * r);
                    }
                    if i < n {
                        let b = i * 4;
                        for j in 0..3 {
                            segi.extend([b + j, b + 4 + j, b + 5 + j, b + j, b + 5 + j, b + 1 + j]);
                        }
                    }
                }
                p.push((
                    Geometry::new(titik, vec![], vec![], segi).smooth(40.),
                    emas().double_sided(),
                ));
                for i in 0..7 {
                    let a = (i as f32 + 0.5) / 7. * std::f32::consts::TAU;
                    p.push((
                        Geometry::sphere(r * 0.075, 20, 14).translate(
                            a.sin() * r * 1.0,
                            r * 0.80,
                            a.cos() * r * 1.0,
                        ),
                        licin(if i % 2 == 0 { 0xc8202c } else { 0x2050c8 }),
                    ));
                }
                v.extend(p.into_iter().map(|(g, m)| (t(g), m)));
            }
            Kepala::HelmAntariksa => {
                v.push((
                    Geometry::sphere(r * 1.32, 64, 40),
                    Material::standard(0xcfe8f4)
                        .opacity(0.13)
                        .roughness(0.04)
                        .clearcoat(1.),
                ));
                v.push((
                    Geometry::torus(r * 0.86, r * 0.13, 20, 64)
                        .rotate_x(std::f32::consts::FRAC_PI_2)
                        .translate(0., -r * 1.0, 0.),
                    Material::standard(0xe4e6ea).roughness(0.4),
                ));
            }
            Kepala::Peci(w) => v.push((
                t(bubut(&[
                    (1.0 * r, 0.40 * r),
                    (1.02 * r, 0.42 * r),
                    (0.90 * r, 1.12 * r),
                    (0.86 * r, 1.16 * r),
                    (0.001, 1.17 * r),
                ])
                .scale(0.92, 1., 1.06)),
                kain(w),
            )),
            Kepala::RambutPendek(w) | Kepala::RambutPanjang(w) => {
                let bahan = Material::standard(w).roughness(0.55);
                v.push((kubah(r * 1.07, 1.45).rotate_x(-0.42), bahan.clone()));
                // A parted fringe of soft locks.
                for (x, z, p, a) in [
                    (-0.45, 0.80, 0.42, 0.5),
                    (0.10, 0.92, 0.46, -0.35),
                    (0.58, 0.74, 0.38, -0.75),
                ] {
                    v.push((
                        Geometry::sphere(1., 32, 20)
                            .scale(r * p, r * 0.17, r * 0.14)
                            .rotate_z(a)
                            .translate(x * r, r * 0.60, z * r),
                        bahan.clone(),
                    ));
                }
                if matches!(q, Kepala::RambutPanjang(_)) {
                    v.push((
                        Geometry::sphere(1., 48, 32)
                            .scale(r * 1.10, r * 1.35, r * 0.62)
                            .translate(0., -r * 0.42, -r * 0.52),
                        bahan,
                    ));
                }
            }
        }
    }
    let bola = |x: f32, y: f32, k: f32| vec3(x, y, (1. - x * x - y * y).max(0.).sqrt()) * (r * k);
    match k.muka {
        Some(Muka::Kacamata | Muka::KacamataHitam) => {
            let hitam = k.muka == Some(Muka::KacamataHitam);
            let rangka = licin(0x1c1a1c);
            for s in [-1., 1.] {
                let c = vec3(s * 0.45, 0.11, 0.97) * r;
                let g = |g: Geometry| g.rotate_y(s * 0.40).translate(c.x, c.y, c.z);
                v.push((
                    g(Geometry::torus(r * 0.30, r * 0.030, 14, 48)),
                    rangka.clone(),
                ));
                let kaca = Material::standard(if hitam { 0x0c0c10 } else { 0xdcecf4 })
                    .roughness(0.05)
                    .clearcoat(1.);
                v.push((
                    g(Geometry::circle(r * 0.29, 40)),
                    if hitam { kaca } else { kaca.opacity(0.16) },
                ));
                let p = [
                    vec3(s * 0.72, 0.12, 0.84),
                    vec3(s * 0.99, 0.11, 0.40),
                    vec3(s * 1.03, 0.08, -0.05),
                ]
                .map(|p| p * r);
                v.push((Geometry::tube(&p, r * 0.022, 8), rangka.clone()));
            }
            v.push((
                Geometry::tube(
                    &[
                        vec3(-0.17, 0.14, 1.07) * r,
                        vec3(0., 0.18, 1.09) * r,
                        vec3(0.17, 0.14, 1.07) * r,
                    ],
                    r * 0.024,
                    8,
                ),
                rangka,
            ));
        }
        Some(Muka::Kumis(w)) => {
            for s in [-1., 1.] {
                let p = bola(s * 0.15, -0.10, 1.01);
                v.push((
                    Geometry::sphere(1., 28, 18)
                        .scale(r * 0.19, r * 0.075, r * 0.06)
                        .rotate_z(-s * 0.22)
                        .rotate_y(s * 0.15)
                        .translate(p.x, p.y, p.z),
                    Material::standard(w).roughness(0.7),
                ));
            }
        }
        None => {}
    }
    v
}
