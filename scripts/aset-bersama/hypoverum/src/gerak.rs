//! Movements of the character, and how one leads into the next.
//!
//! Every movement plays a recorded human clip. Gestures add places for the hands, a lean of the
//! chest and a turn of the head on top of it.
use crate::wajah::{Alis, Mata, Mulut, Wajah};
use fframes::three_d::{Vec3, vec3};
use std::f32::consts::{PI, TAU};

/// Slow, fast, slow; 0 to 1.
pub fn halus(t: f32) -> f32 {
    let t = t.clamp(0., 1.);
    t * t * (3. - 2. * t)
}
/// Fast start, soft end.
pub fn keluar(t: f32) -> f32 {
    1. - (1. - t.clamp(0., 1.)).powi(3)
}
/// Slow start, fast end.
pub fn masuk(t: f32) -> f32 {
    t.clamp(0., 1.).powi(3)
}
/// Overshoots by about a tenth and settles.
pub fn lenting(t: f32) -> f32 {
    let u = t.clamp(0., 1.) - 1.;
    1. + 2.7 * u.powi(3) + 1.7 * u * u
}
/// Values between keys `(second, value)`, each stretch eased.
pub fn kunci(t: f32, k: &[(f32, f32)]) -> f32 {
    let Some(i) = k.iter().rposition(|k| k.0 <= t) else {
        return k.first().map_or(0., |k| k.1);
    };
    match k.get(i + 1) {
        Some(b) => k[i].1 + (b.1 - k[i].1) * halus((t - k[i].0) / (b.0 - k[i].0).max(1e-4)),
        None => k[i].1,
    }
}
fn ayun(t: f32, periode: f32, fase: f32) -> f32 {
    (TAU * (t / periode + fase)).sin()
}
/// Blinks at uneven moments.
fn kedip(t: f32) -> f32 {
    let i = (t / 3.1).floor();
    let mulai = i * 3.1 + 0.9 + 1.5 * (i * 12.9898).sin().abs();
    let u = t - mulai;
    kunci(u, &[(0., 0.), (0.05, 1.), (0.08, 1.), (0.16, 0.)])
}

/// Size of something that pops into the picture `t` seconds after its cue.
pub fn muncul(t: f32) -> f32 {
    if t < 0. {
        0.001
    } else {
        lenting(t / 0.24).max(0.001)
    }
}

/// Clips of `models/gerak` that the movements use.
pub const KLIP: &[&str] = &[
    "m_idle_waiting_01",
    "m_gestic_listen_neutral_01",
    "m_gestic_listen_sad_01",
    "m_gestic_talk_angry_01",
    "m_gestic_laugh_low",
    "m_gestic_presentation_right_01",
    "m_cheer_01",
    "m_walk_neutral_01",
    "m_walk_slow_01",
    "m_run_neutral",
    "m_sit_down_chair_01",
];

#[derive(Debug, Clone, Copy, PartialEq)]
pub enum Titik {
    /// Upper chest.
    Dada,
    /// Middle of the head.
    Kepala,
}
/// Bend of thumb, first, second and third finger in radians.
pub type Jari = [f32; 4];
pub const TERBUKA: Jari = [0.05, 0.08, 0.05, 0.10];
pub const LEMAS: Jari = [0.20, 0.35, 0.40, 0.50];
pub const KEPAL: Jari = [0.75, 1.35, 1.40, 1.40];
pub const TELUNJUK: Jari = [0.80, 0.02, 1.40, 1.40];
pub const DAMAI: Jari = [0.90, 0.02, 0.02, 1.40];
pub const JEMPOL: Jari = [-0.15, 1.40, 1.40, 1.40];
pub const GENGGAM: Jari = [0.60, 1.05, 1.05, 1.05];

/// Place of a wrist in meters: +X is the left side of the figure, +Z is in front of it.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Sasaran {
    pub dasar: Titik,
    pub p: Vec3,
    /// Side to which the elbow bends.
    pub siku: Vec3,
    pub jari_ke: Vec3,
    pub telapak: Vec3,
    pub jari: Jari,
    /// The hand touches the head.
    pub sentuh: bool,
}
impl Sasaran {
    /// For the left arm.
    pub fn dada(x: f32, y: f32, z: f32) -> Self {
        Self {
            dasar: Titik::Dada,
            p: vec3(x, y, z),
            siku: vec3(0.7, -0.7, -0.3),
            jari_ke: vec3(0.1, 1., 0.1),
            telapak: Vec3::Z,
            jari: LEMAS,
            sentuh: false,
        }
    }
    pub fn tangan(self, jari_ke: Vec3, telapak: Vec3, jari: Jari) -> Self {
        Self {
            jari_ke,
            telapak,
            jari,
            ..self
        }
    }
    pub fn siku(self, siku: Vec3) -> Self {
        Self { siku, ..self }
    }
    /// The same for the other arm.
    pub fn cermin(self) -> Self {
        let c = |v: Vec3| vec3(-v.x, v.y, v.z);
        Self {
            p: c(self.p),
            siku: c(self.siku),
            jari_ke: c(self.jari_ke),
            telapak: c(self.telapak),
            ..self
        }
    }
}
/// State of the figure at one moment.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Sikap {
    pub klip: &'static str,
    pub ulang: bool,
    /// The recording may move the body away from its place.
    pub pindah: bool,
    /// Forward lean and sideways lean of the chest, in radians.
    pub condong: f32,
    pub miring: f32,
    /// Turn, nod (positive down) and tilt of the head.
    pub tengok: (f32, f32, f32),
    /// Hips lowered, body lifted off the ground, in meters.
    pub turun: f32,
    pub naik: f32,
    /// 0 stands, 1 lies on the back.
    pub jatuh: f32,
    pub kiri: Option<Sasaran>,
    pub kanan: Option<Sasaran>,
    pub wajah: Wajah,
}

#[derive(Debug, Clone, Copy, PartialEq)]
pub enum Gerak {
    /// Stands, breathes and blinks.
    Diam,
    Mendengar,
    /// Talks with one hand, then the other.
    Menjelaskan,
    /// Shows something on the left side of the picture with an open hand.
    Mempersilakan,
    /// Points up beside the head.
    Menunjuk,
    /// Points at something on the right side of the picture.
    MenunjukSamping,
    Melambai,
    /// Holds something before the chest; see [`crate::Tokoh::genggam`].
    Memegang,
    /// Holds something up beside the head.
    Mengangkat,
    Berpikir,
    AngkatBahu,
    SilangTangan,
    Jempol,
    Damai,
    Tepuk,
    TepukJidat,
    Senang,
    Tertawa,
    Sedih,
    Marah,
    /// Jumps and stays wide-eyed.
    Kaget,
    Takut,
    Lelah,
    /// Loops on the spot. Move the figure by [`crate::Tokoh::laju`].
    Jalan,
    JalanPelan,
    Lari,
    /// One jump of 1.1 s.
    Lompat,
    /// Sits down on the seat behind it.
    Duduk,
    /// Slips and lies on the back after 0.5 s.
    Jatuh,
}
impl Gerak {
    pub const SEMUA: [Gerak; 29] = {
        use Gerak::*;
        [
            Diam,
            Mendengar,
            Menjelaskan,
            Mempersilakan,
            Menunjuk,
            MenunjukSamping,
            Melambai,
            Memegang,
            Mengangkat,
            Berpikir,
            AngkatBahu,
            SilangTangan,
            Jempol,
            Damai,
            Tepuk,
            TepukJidat,
            Senang,
            Tertawa,
            Sedih,
            Marah,
            Kaget,
            Takut,
            Lelah,
            Jalan,
            JalanPelan,
            Lari,
            Lompat,
            Duduk,
            Jatuh,
        ]
    };
    /// State `t` seconds after the movement began.
    pub fn sikap(self, t: f32) -> Sikap {
        let t = t.max(0.);
        let alis = |tinggi, miring, angkat| Alis {
            tinggi,
            miring,
            angkat,
        };
        let mut p = Sikap {
            klip: "m_idle_waiting_01",
            ulang: true,
            pindah: false,
            condong: 0.012 * ayun(t, 2.6, 0.),
            miring: 0.,
            tengok: (
                0.05 * ayun(t, 5.1, 0.3),
                0.02 * ayun(t, 3.7, 0.),
                0.03 * ayun(t, 4.3, 0.1),
            ),
            turun: 0.,
            naik: 0.,
            jatuh: 0.,
            kiri: None,
            kanan: None,
            wajah: Wajah {
                hadap: (0., 0.),
                mata: Mata::Titik,
                alis: alis(27., -3., 0.),
                mulut: Mulut::Senyum,
                kedip: kedip(t),
                bicara: None,
                keringat: 0.,
                tangis: 0.,
            },
        };
        // A quick accent every `n` seconds: 1 at the hit, then settles.
        let aksen = |n: f32| {
            kunci(
                (t % n) / n,
                &[(0., 0.), (0.12, 1.), (0.3, 0.55), (0.75, 0.45), (1., 0.)],
            )
        };
        let d = Sasaran::dada;
        let depan = Vec3::Z;
        let w = &mut p.wajah;
        match self {
            Gerak::Diam => {}
            Gerak::Mendengar => {
                p.klip = "m_gestic_listen_neutral_01";
                p.tengok.1 += 0.05 * ayun(t, 1.2, 0.);
            }
            Gerak::Menjelaskan => {
                let (a, b) = (aksen(1.5), aksen(2.2));
                p.kiri = Some(d(0.27 + 0.02 * a, -0.06 + 0.07 * a, 0.20).tangan(
                    vec3(0.45, 0.8, 0.5),
                    vec3(-0.3, 0.6, 0.8),
                    TERBUKA,
                ));
                p.kanan = Some(
                    d(0.23 + 0.04 * b, -0.13 + 0.07 * b, 0.21)
                        .tangan(vec3(0.5, 0.35, 0.9), vec3(-0.1, 1., 0.1), LEMAS)
                        .cermin(),
                );
                p.tengok = (0.12 * ayun(t, 3.4, 0.), -0.05 * a, 0.06 * ayun(t, 1.9, 0.));
                p.miring = 0.03 * ayun(t, 3., 0.1);
                w.alis = alis(28. + 6. * a, -5., 0.);
            }
            Gerak::Mempersilakan => {
                p.kanan = Some(
                    d(0.38, 0.02 + 0.02 * aksen(2.), 0.12)
                        .tangan(vec3(0.9, 0.25, 0.25), vec3(0.1, 0.8, 0.6), TERBUKA)
                        .cermin(),
                );
                p.tengok = (-0.30, 0., -0.04);
                p.miring = 0.05;
                w.alis.tinggi = 31.;
            }
            Gerak::Menunjuk => {
                let a = aksen(1.3);
                p.kiri = Some(d(0.29, 0.10 + 0.03 * a, 0.16).tangan(
                    vec3(-0.05, 1., 0.05),
                    depan,
                    TELUNJUK,
                ));
                p.tengok = (0.10, -0.06, 0.05);
                p.miring = 0.03;
                w.alis = alis(30., 6., 6. * a);
                w.mulut = Mulut::Tawa;
            }
            Gerak::MenunjukSamping => {
                let a = aksen(1.6);
                p.kiri = Some(d(0.42 + 0.02 * a, 0.09, 0.14).tangan(
                    vec3(1., 0.12, 0.12),
                    vec3(0., -0.3, 1.),
                    TELUNJUK,
                ));
                p.tengok = (0.42, 0., 0.);
                p.miring = -0.06 - 0.02 * a;
                w.alis.tinggi = 32.;
            }
            Gerak::Melambai => {
                let a = ayun(t, 0.62, 0.);
                p.kanan = Some(
                    d(0.33 + 0.03 * a, 0.17, 0.12)
                        .tangan(vec3(0.35 * a + 0.1, 1., 0.), depan, TERBUKA)
                        .cermin(),
                );
                p.tengok.2 = 0.09 + 0.03 * a;
                w.mata = Mata::Riang;
                w.mulut = Mulut::Tawa;
            }
            Gerak::Memegang => {
                p.kiri = Some(d(0.12, -0.05, 0.25).tangan(
                    vec3(-0.75, 0.25, 0.6),
                    vec3(-0.6, 0., -0.8),
                    GENGGAM,
                ));
                p.tengok = (0.12, 0.08, 0.03);
            }
            Gerak::Mengangkat => {
                p.kiri = Some(d(0.32, 0.12 + 0.01 * ayun(t, 2.6, 0.), 0.15).tangan(
                    vec3(-0.35, 0.35, 0.9),
                    vec3(-0.9, 0., -0.3),
                    GENGGAM,
                ));
                p.tengok = (0.30, -0.08, 0.05);
                w.mulut = Mulut::Tawa;
            }
            Gerak::Berpikir => {
                p.kanan = Some(Sasaran {
                    dasar: Titik::Kepala,
                    sentuh: true,
                    ..d(0.065, -0.245, 0.17)
                        .tangan(
                            vec3(-0.25, 0.9, 0.05),
                            vec3(0., 0.2, -1.),
                            [0.1, 0.9, 1.2, 1.3],
                        )
                        .siku(vec3(0.6, -0.8, 0.3))
                        .cermin()
                });
                p.kiri = Some(d(0.01, -0.17, 0.205).tangan(
                    vec3(-1., 0.12, 0.05),
                    vec3(0., 0.1, -1.),
                    KEPAL,
                ));
                p.tengok = (
                    0.10 + 0.08 * ayun(t, 3.6, 0.2),
                    -0.16,
                    0.08 + 0.04 * ayun(t, 3.6, 0.),
                );
                w.hadap = (0.10, -0.25);
                w.mata = Mata::Titik;
                w.mulut = Mulut::Miring;
                w.alis = alis(28., 2., 14.);
            }
            Gerak::AngkatBahu => {
                let a = kunci(t, &[(0., 0.), (0.22, 1.), (0.9, 0.85), (1.4, 0.6)]);
                let l = d(0.31, -0.10 + 0.08 * a, 0.17).tangan(
                    vec3(0.8, 0.15, 0.45),
                    vec3(-0.1, 1., 0.1),
                    TERBUKA,
                );
                (p.kiri, p.kanan) = (Some(l), Some(l.cermin()));
                p.tengok = (0., 0., 0.20 * a);
                w.mulut = Mulut::Datar;
                w.alis = alis(28. + 9. * a, -8., 0.);
            }
            Gerak::SilangTangan => {
                p.kiri = Some(
                    d(-0.09, -0.07, 0.215)
                        .tangan(vec3(-1., 0.2, -0.15), vec3(0., 0., -1.), LEMAS)
                        .siku(vec3(0.8, -0.6, 0.3)),
                );
                p.kanan = Some(
                    d(-0.07, -0.12, 0.245)
                        .tangan(vec3(-1., 0.15, -0.1), vec3(0., 0., -1.), LEMAS)
                        .siku(vec3(0.8, -0.6, 0.3))
                        .cermin(),
                );
                w.mata = Mata::Berat;
                w.mulut = Mulut::Datar;
                w.alis = alis(24., 6., 9.);
            }
            Gerak::Jempol | Gerak::Damai => {
                let a = kunci(t, &[(0., 0.), (0.18, 1.2), (0.32, 1.)]);
                let l = d(0.27, 0.02 + 0.06 * a, 0.20);
                p.kiri = Some(if self == Gerak::Jempol {
                    l.tangan(vec3(-0.7, 0.05, 0.7), vec3(-0.7, 0., -0.7), JEMPOL)
                } else {
                    l.tangan(vec3(0.1, 1., 0.05), depan, DAMAI)
                });
                p.tengok = (0.06, 0., 0.12 * a);
                w.mata = Mata::Riang;
            }
            Gerak::Tepuk => {
                let a = 0.5 - 0.5 * ayun(t, 0.36, 0.25);
                let l = d(0.035 + 0.09 * a, -0.02, 0.24).tangan(
                    vec3(-0.1, 0.75, 0.6),
                    vec3(-1., 0., 0.),
                    TERBUKA,
                );
                (p.kiri, p.kanan) = (Some(l), Some(l.cermin()));
                w.mata = Mata::Riang;
                w.mulut = Mulut::Tawa;
            }
            Gerak::TepukJidat => {
                let a = kunci(t, &[(0., 0.), (0.16, 1.)]);
                p.kiri = Some(Sasaran {
                    dasar: Titik::Kepala,
                    sentuh: a > 0.5,
                    ..d(0.20 - 0.05 * a, 0.02, 0.36 - 0.13 * a)
                        .tangan(vec3(-0.65, 0.75, 0.), vec3(-0.1, 0., -1.), TERBUKA)
                        .siku(vec3(0.9, -0.4, 0.2))
                });
                p.tengok = (0., 0.22 * a, 0.10 * a);
                w.mata = Mata::Kejang;
                w.mulut = Mulut::Miring;
            }
            Gerak::Senang => {
                p.klip = "m_cheer_01";
                let u = (t / 0.62).fract();
                let naik = (u * PI).sin();
                p.naik = 0.10 * naik;
                p.turun = 0.05 * (1. - naik).powi(3);
                let l = d(0.30, 0.20 + 0.03 * naik, 0.06).tangan(vec3(0.1, 1., 0.), depan, KEPAL);
                (p.kiri, p.kanan) = (Some(l), Some(l.cermin()));
                p.tengok.1 = -0.10;
                w.mata = Mata::Riang;
                w.mulut = Mulut::Tawa;
                w.alis.tinggi = 32.;
            }
            Gerak::Tertawa => {
                p.klip = "m_gestic_laugh_low";
                p.tengok.1 = -0.12 + 0.05 * ayun(t, 0.24, 0.);
                w.mata = Mata::Riang;
                w.mulut = Mulut::Tawa;
                w.alis.tinggi = 31.;
            }
            Gerak::Sedih => {
                p.klip = "m_gestic_listen_sad_01";
                p.condong = 0.12;
                p.tengok = (0.08, 0.30, 0.08);
                w.mata = Mata::Kaca;
                w.mulut = Mulut::Sedih;
                w.alis = alis(28., -13., 0.);
                w.tangis = kunci(t, &[(0.5, 0.), (1.4, 1.)]);
            }
            Gerak::Marah => {
                p.klip = "m_gestic_talk_angry_01";
                let g = 0.006 * ayun(t, 0.085, 0.);
                let l = d(0.27 + g, -0.17, 0.10).tangan(
                    vec3(0.05, -0.6, 0.7),
                    vec3(-1., 0., 0.),
                    KEPAL,
                );
                (p.kiri, p.kanan) = (Some(l), Some(l.cermin()));
                p.condong = 0.10;
                p.tengok = (g * 3., 0.08, 0.);
                w.alis = alis(19., 15., 0.);
                w.mulut = Mulut::Gigi;
            }
            Gerak::Kaget => {
                let a = kunci(
                    t,
                    &[(0., 0.), (0.07, -0.25), (0.2, 1.), (0.36, 0.), (3600., 0.)],
                );
                let g = 0.004 * ayun(t, 0.09, 0.);
                p.naik = 0.12 * a.max(0.);
                p.turun = 0.05 * (-a).max(0.) * 4.;
                let l = d(0.29 + g, 0.09, 0.17).tangan(vec3(0.25, 1., 0.), depan, TERBUKA);
                (p.kiri, p.kanan) = (Some(l), Some(l.cermin()));
                p.condong = -0.10;
                w.mata = Mata::Belalak;
                w.mulut = Mulut::Teriak;
                w.alis = alis(42., -8., 0.);
                w.keringat = halus((t - 0.3) / 0.2);
                w.kedip = 0.;
            }
            Gerak::Takut => {
                let g = 0.005 * ayun(t, 0.1, 0.);
                let l = d(0.055 + g, 0.04, 0.225)
                    .tangan(vec3(-0.15, 1., 0.1), vec3(-0.6, 0., -0.8), KEPAL)
                    .siku(vec3(0.3, -1., 0.));
                (p.kiri, p.kanan) = (
                    Some(l),
                    Some(Sasaran {
                        p: vec3(-0.055 + g, 0.04, 0.225),
                        ..l.cermin()
                    }),
                );
                p.turun = 0.045;
                p.condong = 0.08;
                let lirik = ayun(t, 1.7, 0.);
                p.tengok = (
                    0.28 * lirik.signum() * halus(lirik.abs() * 3.) + g,
                    0.02,
                    0.,
                );
                w.mata = Mata::Belalak;
                w.mulut = Mulut::Gemetar;
                w.alis = alis(38., -14., 0.);
                w.keringat = 1.;
            }
            Gerak::Lelah => {
                let a = 0.5 + 0.5 * ayun(t, 1.15, 0.);
                p.condong = 0.42 + 0.06 * a;
                p.turun = 0.05 + 0.012 * a;
                let l = d(0.17, -0.31, 0.21)
                    .tangan(vec3(-0.1, -0.8, 0.5), vec3(0., -0.5, -0.8), LEMAS)
                    .siku(vec3(1., 0.1, -0.2));
                (p.kiri, p.kanan) = (Some(l), Some(l.cermin()));
                p.tengok = (0., -0.42 + 0.05 * a, 0.05);
                w.mata = Mata::Berat;
                w.mulut = Mulut::Bulat;
                w.alis = alis(24., -10., 0.);
                w.keringat = 1.;
            }
            Gerak::Jalan => p.klip = "m_walk_neutral_01",
            Gerak::JalanPelan => {
                p.klip = "m_walk_slow_01";
                w.mulut = Mulut::Datar;
            }
            Gerak::Lari => {
                p.klip = "m_run_neutral";
                p.condong = 0.08;
                w.mulut = Mulut::Bulat;
                w.alis = alis(24., 7., 0.);
            }
            Gerak::Lompat => {
                let naik = if (0.24..0.84).contains(&t) {
                    let u = (t - 0.24) / 0.6;
                    4. * u * (1. - u)
                } else {
                    0.
                };
                p.naik = 0.34 * naik;
                p.turun = kunci(
                    t,
                    &[
                        (0., 0.),
                        (0.18, 0.10),
                        (0.26, 0.),
                        (0.84, 0.),
                        (0.92, 0.09),
                        (1.1, 0.),
                    ],
                );
                p.condong = p.turun * 2.;
                let a = kunci(
                    t,
                    &[(0., 0.), (0.18, -0.4), (0.34, 1.), (0.75, 0.9), (0.95, 0.)],
                );
                let l = d(
                    0.25 + 0.05 * a.max(0.),
                    -0.20 + 0.36 * a.max(0.),
                    0.04 + 0.25 * a.min(0.) + 0.08 * a.max(0.),
                )
                .tangan(vec3(0.2, a, 0.2), vec3(-0.5, 0., 0.8), LEMAS);
                (p.kiri, p.kanan) = (Some(l), Some(l.cermin()));
                w.mulut = Mulut::Tawa;
            }
            Gerak::Duduk => {
                p.klip = "m_sit_down_chair_01";
                (p.ulang, p.pindah) = (false, true);
            }
            Gerak::Jatuh => {
                p.jatuh = kunci(
                    t,
                    &[(0., 0.), (0.14, 0.1), (0.5, 1.03), (0.62, 0.95), (0.74, 1.)],
                );
                p.naik = 0.10 * (t / 0.5 * PI).sin().max(0.) * f32::from(u8::from(t < 0.5));
                let a = halus(t / 0.4);
                let l = d(0.33, -0.05 + 0.18 * a, 0.03).tangan(vec3(0.6, 0.8, 0.), depan, TERBUKA);
                p.kiri = Some(l);
                p.kanan = Some(Sasaran {
                    p: vec3(-0.35, 0.02, 0.04),
                    ..l.cermin()
                });
                w.kedip = 0.;
                w.mata = if t < 0.5 { Mata::Belalak } else { Mata::Kejang };
                w.mulut = if t < 0.5 {
                    Mulut::Teriak
                } else {
                    Mulut::Gemetar
                };
                w.alis = alis(36., -9., 0.);
            }
        }
        p
    }
}

/// Movements of a scene: `(second it begins, movement)`. A change takes 0.34 s.
#[derive(Debug, Clone, PartialEq)]
pub struct Naskah(pub Vec<(f32, Gerak)>);
impl Naskah {
    pub const ALIH: f32 = 0.34;
    pub fn new(isi: impl Into<Vec<(f32, Gerak)>>) -> Self {
        Self(isi.into())
    }
    /// State now, state of the movement before it, and how far the change has come. The way
    /// overshoots a little.
    pub fn saat(&self, t: f32) -> (Sikap, Sikap, f32) {
        let Some(i) = self.0.iter().rposition(|k| k.0 <= t) else {
            let s = self.0.first().map_or(Gerak::Diam, |k| k.1).sikap(0.);
            return (s, s, 1.);
        };
        let kini = self.0[i].1.sikap(t - self.0[i].0);
        let u = (t - self.0[i].0) / Self::ALIH;
        if i == 0 || u >= 1. {
            return (kini, kini, 1.);
        }
        let (mulai, g) = self.0[i - 1];
        (kini, g.sikap(t - mulai), lenting(u))
    }
    pub fn klip(&self) -> Vec<(&'static str, f32, bool)> {
        self.0
            .iter()
            .map(|(m, g)| (g.sikap(0.), m))
            .map(|(s, m)| (s.klip, *m, s.ulang))
            .collect()
    }
    /// The face changes its shapes behind a blink.
    pub fn wajah(&self, t: f32) -> Wajah {
        let (kini, dulu, k) = self.saat(t);
        let (a, b) = (dulu.wajah, kini.wajah);
        let c = if k >= 0.4 { b } else { a };
        let m = |a: f32, b: f32| a + (b - a) * k;
        let m01 = |a: f32, b: f32| a + (b - a) * k.clamp(0., 1.);
        let tutup = if a.mata == b.mata {
            0.
        } else {
            (1. - (k - 0.4).abs() / 0.35).clamp(0., 1.)
        };
        Wajah {
            hadap: (m(a.hadap.0, b.hadap.0), m(a.hadap.1, b.hadap.1)),
            alis: Alis {
                tinggi: m(a.alis.tinggi, b.alis.tinggi),
                miring: m(a.alis.miring, b.alis.miring),
                angkat: m(a.alis.angkat, b.alis.angkat),
            },
            kedip: m01(a.kedip, b.kedip).max(tutup),
            keringat: m01(a.keringat, b.keringat),
            tangis: m01(a.tangis, b.tangis),
            ..c
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn peralihan_mulus() {
        let n = Naskah::new([
            (0., Gerak::Menjelaskan),
            (1., Gerak::Kaget),
            (2., Gerak::Takut),
            (3., Gerak::Senang),
        ]);
        let letak = |t: f32| {
            let (b, a, k) = n.saat(t);
            let p = |s: Sikap| s.kiri.map_or(Vec3::ZERO, |l| l.p);
            p(a).lerp(p(b), k)
        };
        for i in 0..900 {
            let t = i as f32 / 240.;
            assert!((letak(t) - letak(t + 1. / 240.)).length() < 0.03, "{t}");
        }
    }
    #[test]
    fn klip_terdaftar() {
        for g in Gerak::SEMUA {
            assert!(KLIP.contains(&g.sikap(0.).klip), "{g:?}");
        }
    }
}
