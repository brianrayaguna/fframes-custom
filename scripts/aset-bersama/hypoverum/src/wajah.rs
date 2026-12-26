//! The face: drawn as vector shapes in each frame and laid on the 3D head.
//! Units: the radius of the head is 100, the origin is the middle of the face, y points down.
use crate::warna::GARIS;
use fframes::{Svgr, svgr};

type Titik = (f32, f32);

#[derive(Debug, Clone, Copy, PartialEq)]
pub enum Mata {
    Titik,
    /// Two rough strokes: doubt.
    Coret,
    /// White eyes under a heavy lid.
    Berat,
    /// Closed, curved downwards: content.
    Tutup,
    /// Closed, curved upwards: joy.
    Riang,
    /// Pressed shut: pain, effort.
    Kejang,
    Belalak,
    /// Wet and worried.
    Kaca,
}
#[derive(Debug, Clone, Copy, PartialEq)]
pub enum Mulut {
    Miring,
    Senyum,
    Sedih,
    Datar,
    Tawa,
    Teriak,
    /// Clenched teeth.
    Gigi,
    /// A small round mouth.
    Bulat,
    /// Wavy: fear, sickness.
    Gemetar,
}
/// Height above the eyes; slope positive looks angry, negative worried.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Alis {
    pub tinggi: f32,
    pub miring: f32,
    /// Lifts one brow: doubt.
    pub angkat: f32,
}
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Wajah {
    /// Turn of the head: x -1 (left) to 1 (right), y -1 (up) to 1 (down).
    pub hadap: Titik,
    pub mata: Mata,
    pub alis: Alis,
    pub mulut: Mulut,
    /// 0 open, 1 closed.
    pub kedip: f32,
    /// While talking: opening and width of the mouth, both 0 to 1.
    pub bicara: Option<Titik>,
    /// Drops of sweat, 0 to 1.
    pub keringat: f32,
    /// Tears, 0 to 1.
    pub tangis: f32,
}
impl Wajah {
    pub fn gambar<'a>(&self) -> Svgr<'a> {
        let h = self.hadap;
        let mata = |s: f32| {
            let (x, y, sempit) = di_wajah(s * 56., -12., h);
            let buka = (1. - self.kedip).clamp(0.08, 1.);
            let cermin = if self.mata == Mata::Coret { 1. } else { s };
            let t = format!(
                "translate({x:.2} {y:.2}) scale({:.3} {buka:.3})",
                cermin * (0.35 + 0.65 * sempit)
            );
            let isi = match self.mata {
                Mata::Titik => {
                    svgr!(<ellipse cx="0" cy="0" rx="12.5" ry="9" fill={GARIS} transform="rotate(20)" />)
                }
                Mata::Coret => {
                    svgr!(<path transform="scale(0.86) rotate(-14)" d="M 17 -12 L -15 -5 L -8 -1 L -20 2 L -10 5 L -17 11 L 10 9 L 5 5 L 19 5 L 10 0 Z" fill={GARIS} stroke={GARIS} stroke-width="2.5" stroke-linejoin="round" />)
                }
                Mata::Berat => svgr!(<g>
                    <path d="M -21 -2 C -18 15 17 17 21 -3 Z" fill="#ffffff" stroke={GARIS} stroke-width="5" stroke-linejoin="round" />
                    <path d="M -27 1 L 26 -7" stroke={GARIS} stroke-width="7" stroke-linecap="round" fill="none" />
                </g>),
                Mata::Tutup => {
                    svgr!(<path d="M -19 -3 C -8 9 10 9 20 -4" fill="none" stroke={GARIS} stroke-width="6.5" stroke-linecap="round" />)
                }
                Mata::Riang => {
                    svgr!(<path d="M -19 6 C -9 -10 10 -10 19 5" fill="none" stroke={GARIS} stroke-width="6.5" stroke-linecap="round" />)
                }
                Mata::Kejang => {
                    svgr!(<path d="M 17 -13 L -12 -1 L 17 10" fill="none" stroke={GARIS} stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round" />)
                }
                Mata::Belalak => svgr!(<g>
                    <ellipse cx="0" cy="-2" rx="20" ry="24" fill="#ffffff" stroke={GARIS} stroke-width="6" />
                    <circle cx="-2" cy="0" r="5.5" fill={GARIS} />
                </g>),
                Mata::Kaca => svgr!(<g>
                    <path d="M -20 0 C -18 -20 16 -24 20 -6 C 22 12 4 18 -8 14 C -16 12 -21 8 -20 0 Z" fill="#ffffff" stroke={GARIS} stroke-width="5.5" stroke-linejoin="round" />
                    <path d="M -10 18 C -2 22 8 21 14 16" fill="none" stroke={GARIS} stroke-width="4" stroke-linecap="round" />
                </g>),
            };
            svgr!(<g transform={t}>{isi}</g>)
        };
        let alis = |s: f32| {
            let a = self.alis;
            let naik = if s > 0. { a.angkat } else { 0. };
            let (x, y, sempit) = di_wajah(s * 52., -12. - a.tinggi - naik, h);
            let t = format!(
                "translate({x:.2} {y:.2}) scale({:.3} 1)",
                s * (0.35 + 0.65 * sempit)
            );
            let m = a.miring;
            let d = format!("M -21 {m:.2} Q 2 {:.2} 23 {:.2}", -8. + m * 0.1, -m * 0.7);
            svgr!(<g transform={t}><path d={d} fill="none" stroke={GARIS} stroke-width="6.5" stroke-linecap="round" /></g>)
        };
        let (x, y, sempit) = di_wajah(0., 14., h);
        let tm = format!("translate({x:.2} {y:.2}) scale({sempit:.3} 1)");
        let keringat = (self.keringat > 0.02).then(|| {
            let o = self.keringat.min(1.);
            svgr!(<g opacity={o} fill="#a9d8ee" stroke={GARIS} stroke-width="5" stroke-linejoin="round">
                <path d="M 66 -66 C 78 -50 80 -38 70 -34 C 58 -34 58 -48 66 -66 Z" />
                <path d="M -78 -40 C -66 -26 -66 -14 -74 -11 C -86 -12 -84 -26 -78 -40 Z" />
            </g>)
        });
        let tangis = (self.tangis > 0.02).then(|| {
            let satu = |s: f32| {
                let (x, y, _) = di_wajah(s * 56., 2., h);
                let l = 58. * self.tangis;
                let d = format!("M {:.1} {y:.1} C {:.1} {:.1} {:.1} {:.1} {:.1} {:.1} L {:.1} {:.1} C {:.1} {:.1} {:.1} {:.1} {:.1} {y:.1} Z",
                    x - 9., x - 13., y + l * 0.5, x - 11., y + l * 0.8, x - 10., y + l, x + 10., y + l, x + 13., y + l * 0.8, x + 12., y + l * 0.4, x + 9.);
                svgr!(<path d={d} fill="#a9d8ee" stroke={GARIS} stroke-width="4" stroke-linejoin="round" />)
            };
            svgr!(<g>{satu(-1.)}{satu(1.)}</g>)
        });
        svgr!(<g>{tangis}{mata(-1.)}{mata(1.)}{alis(-1.)}{alis(1.)}<g transform={tm}>{self.mulut()}</g>{keringat}</g>)
    }
    fn mulut<'a>(&self) -> Svgr<'a> {
        if let Some((buka, lebar)) = self.bicara.filter(|b| b.0 > 0.07) {
            return self.mulut_bicara(buka, lebar);
        }
        let lengkung = |d: &'static str| svgr!(<path d={d} fill="none" stroke={GARIS} stroke-width="7" stroke-linecap="round" stroke-linejoin="round" />);
        let rongga = |luar: &'static str, lidah: &'static str| {
            svgr!(<g>
            <path d={luar} fill="#5b2a28" />
            <path d={lidah} fill="#d99b95" />
            <path d={luar} fill="none" stroke={GARIS} stroke-width="6.5" stroke-linejoin="round" />
        </g>)
        };
        match self.mulut {
            Mulut::Miring => {
                svgr!(<path d="M -35 28 L -28 12 C -12 2 14 1 40 12 C 14 7 -8 9 -25 18 Z" fill={GARIS} stroke={GARIS} stroke-width="2" stroke-linejoin="round" />)
            }
            Mulut::Senyum => lengkung("M -28 12 C -13 30 16 30 31 9"),
            Mulut::Sedih => lengkung("M -25 30 C -12 13 14 13 26 28"),
            Mulut::Datar => lengkung("M -25 21 L 27 19"),
            Mulut::Gemetar => lengkung(
                "M -34 24 C -28 12 -20 12 -14 21 C -8 29 -2 28 3 19 C 9 11 16 13 20 22 C 25 28 30 26 34 17",
            ),
            Mulut::Bulat => rongga(
                "M 0 6 C 15 6 19 20 17 32 C 15 46 -13 47 -16 32 C -19 18 -14 6 0 6 Z",
                "M -11 36 C -5 28 8 28 13 35 C 10 44 -8 44 -11 36 Z",
            ),
            Mulut::Tawa => rongga(
                "M -40 8 C -15 15 17 9 40 -4 C 45 24 28 48 0 48 C -24 48 -38 34 -40 8 Z",
                "M -23 39 C -8 22 16 20 33 24 C 25 42 14 48 0 48 C -10 48 -18 45 -23 39 Z",
            ),
            Mulut::Teriak => rongga(
                "M -42 26 C -36 8 -23 15 -14 8 C -4 1 6 12 17 6 C 30 -1 42 8 44 26 C 48 54 25 66 0 66 C -27 66 -48 50 -42 26 Z",
                "M -31 54 C -18 35 21 33 35 49 C 25 62 12 66 0 66 C -12 66 -25 62 -31 54 Z",
            ),
            Mulut::Gigi => svgr!(<g>
                <path d="M -38 12 C -14 4 16 2 38 6 C 42 18 40 30 34 38 C 12 42 -14 44 -34 42 C -40 34 -42 22 -38 12 Z" fill="#ffffff" stroke={GARIS} stroke-width="6.5" stroke-linejoin="round" />
                <path d="M -39 26 C -14 22 16 20 39 21 M -20 8 L -20 43 M 0 5 L 0 43 M 20 4 L 20 40" fill="none" stroke={GARIS} stroke-width="4" />
            </g>),
        }
    }
    /// A talking mouth that keeps the mood of the face.
    fn mulut_bicara<'a>(&self, buka: f32, lebar: f32) -> Svgr<'a> {
        let sudut = match self.mulut {
            Mulut::Senyum | Mulut::Tawa => -9.,
            Mulut::Sedih | Mulut::Gemetar | Mulut::Teriak => 9.,
            Mulut::Miring | Mulut::Gigi => 5.,
            _ => -2.,
        };
        let b = buka.clamp(0.1, 1.);
        let w = 19. + 17. * lebar;
        let (atas, bawah) = (11. - 5. * b, 17. + 33. * b);
        let y = 15. + sudut * (0.5 + 0.5 * b);
        let d = format!(
            "M {:.1} {y:.1} C {:.1} {atas:.1} {:.1} {atas:.1} {w:.1} {:.1} C {:.1} {bawah:.1} {:.1} {:.1} {:.1} {y:.1} Z",
            -w,
            -w * 0.45,
            w * 0.45,
            y - 3.,
            w * 0.95,
            -w * 0.9,
            bawah + 2.,
            -w
        );
        let l = campur(atas, bawah, 0.62);
        let lidah = format!(
            "M {:.1} {:.1} C {:.1} {l:.1} {:.1} {l:.1} {:.1} {:.1} C {:.1} {:.1} {:.1} {:.1} {:.1} {:.1} Z",
            -w * 0.6,
            bawah - 9. * b,
            -w * 0.2,
            w * 0.35,
            w * 0.66,
            bawah - 10. * b,
            w * 0.35,
            bawah + 0.5,
            -w * 0.3,
            bawah + 1.,
            -w * 0.6,
            bawah - 9. * b
        );
        svgr!(<g>
            <path d={d.clone()} fill="#5b2a28" />
            <path d={lidah} fill="#d99b95" />
            <path d={d} fill="none" stroke={GARIS} stroke-width="6.5" stroke-linejoin="round" />
        </g>)
    }
}

/// A place of the face after the head turned, and how narrow things look there.
fn di_wajah(x: f32, y: f32, hadap: Titik) -> (f32, f32, f32) {
    let yaw = hadap.0 * 0.42;
    let a = (x / 100.).clamp(-0.95, 0.95).asin() + yaw;
    (100. * a.sin(), y + hadap.1 * 26., a.cos().max(0.35))
}
fn campur(a: f32, b: f32, t: f32) -> f32 {
    a + (b - a) * t
}
