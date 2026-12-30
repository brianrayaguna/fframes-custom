//! Akting wajah dalam koordinat kepala. Waktu lokal dimulai saat raut berganti.

/// Bentuk dasar. Ganti secara diskret ketika maksud tokoh berubah.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Raut {
    Senyum,
    Girang,
    Tegas,
    Reda,
    Bicara,
    Murka,
    Teriak,
    Tawa,
    Panik,
}

/// Saluran yang dapat diubah setelah mengambil pose, misalnya dari tekanan ucapan.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Mimik {
    pub raut: Raut,
    /// Bukaan rahang 0..1. Untuk bicara gunakan kurva dari rekaman.
    pub buka: f32,
    /// Ketinggian alis 0..1.
    pub alis: f32,
    /// Tekanan pada lipatan dan kelopak 0..1.
    pub tekan: f32,
    /// Gerak mendatar lidah saat berteriak, −1..1.
    pub lidah: f32,
    /// Tahap kemunculan dan jatuhnya keringat 0..1.
    pub keringat: f32,
    /// Lirik mendatar pada wajah murka, −1 kiri sampai 1 kanan.
    pub lirik: f32,
    /// Lirik vertikal, −1 ke atas sampai 1 ke bawah.
    pub lirik_y: f32,
    /// Penutupan kelopak 0..1. Gunakan 1 untuk kedip penuh.
    pub kedip: f32,
}

/// Tinggi bukaan di bawah kumis. Delapan titik dan satu penutup per 40 frame.
/// Sampel 60 fps pada F66662 sampai F66701. Lihat research/hypoverum/bedah-akting.md.
fn tawa(f: usize) -> f32 {
    const TITIK: [(usize, f32); 9] = [
        (0, 9.),
        (5, 89.),
        (10, 65.),
        (15, 88.),
        (20, 62.),
        (25, 87.),
        (26, 87.),
        (31, 30.),
        (40, 9.),
    ];
    let t = f % 40;
    for &[(a, x), (b, y)] in TITIK.array_windows() {
        if t < b {
            return (x + (y - x) * (t - a) as f32 / (b - a) as f32) / 89.;
        }
    }
    0.
}

impl Raut {
    /// Urutan lembar akting, dari reaksi ringan ke puncak emosi.
    pub const SEMUA: [Self; 9] = [
        Self::Senyum,
        Self::Girang,
        Self::Tegas,
        Self::Reda,
        Self::Bicara,
        Self::Tawa,
        Self::Murka,
        Self::Teriak,
        Self::Panik,
    ];

    /// Nama untuk katalog dan pemeriksaan gambar.
    pub const fn nama(self) -> &'static str {
        match self {
            Self::Senyum => "Senyum",
            Self::Girang => "Girang",
            Self::Tegas => "Tegas",
            Self::Reda => "Reda",
            Self::Bicara => "Bicara",
            Self::Tawa => "Tawa",
            Self::Murka => "Murka",
            Self::Teriak => "Teriak",
            Self::Panik => "Panik",
        }
    }

    /// Laju 60 fps. Beri nomor frame sejak aksen raut, bukan sejak awal film.
    /// Tawa dan teriakan berulang. Ganti raut saat aksi usai.
    pub fn pada(self, frame: usize) -> Mimik {
        let mut m = Mimik {
            raut: self,
            buka: 0.,
            alis: 0.,
            tekan: 0.,
            lidah: 0.,
            keringat: 0.,
            lirik: 0.,
            lirik_y: 0.,
            kedip: 0.,
        };
        match self {
            Self::Tawa => {
                m.buka = tawa(frame);
                m.tekan = tawa((frame % 40 + 38) % 40);
            }
            Self::Girang => {
                m.buka = 1.;
                m.tekan = (frame.min(5) as f32 / 5.).max(0.4);
            }
            Self::Teriak => {
                // Dua ayunan per 25 frame. Ujung lidah bergerak terhadap bibir.
                m.buka = 1.;
                // Simpangan terhadap tengah bibir di F19881 sampai F19905 (piksel).
                const X: [f32; 25] = [
                    6.15, 9.45, 10.55, 9.95, 8.75, 6.15, 3., -0.15, -1.85, -1.85, -0.55, 0.35,
                    4.05, 7.75, 10.05, 10.55, 9.30, 7.65, 4.05, 1.25, -0.75, -1.65, -1.4, 0.70,
                    2.15,
                ];
                m.lidah = (X[frame % 25] - 4.35) / 6.2;
                m.tekan = 1.;
            }
            Self::Reda => {
                // Sisa angkatan alis sesudah pertukaran di F1269.
                m.alis = [25., 19., 13., 8., 4., 0.][frame.min(5)] / 25.;
            }
            Self::Panik => {
                m.keringat = (frame.saturating_sub(6).min(61) as f32) / 61.;
                m.tekan = 1. - frame.min(15) as f32 / 15.;
            }
            Self::Murka | Self::Tegas => m.tekan = 1.,
            Self::Senyum | Self::Bicara => {}
        }
        m
    }
}

mod gambar;

use crate::{Kam, Lembar, Taruh, panggung::taruh_dengan};
use fframes::{FFramesContext, Svgr, svgr};

/// Warna dasar gambar yang disiapkan oleh tahap rias.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Waktu {
    Netral,
    Siang,
    Malam,
    /// Matahari rendah dari kanan.
    Senja,
    /// Lampu sorot dari atas, sekeliling gelap.
    Sorot,
    /// Api dari kiri bawah.
    Api,
}

/// Patokan dalam piksel gambar yang sudah dipangkas, sebelum proyeksi layar.
#[derive(Clone, Copy, Debug)]
pub struct Kepala {
    pub pusat: [f32; 2],
    pub r: f32,
    /// Sudut dalam derajat, positif searah jarum jam.
    pub miring: f32,
    /// Warna dasar dan kilau, dari kostum Blender.
    pub kumis: Option<[&'static str; 2]>,
    pub waktu: Waktu,
}

/// Lembaran polos dan letak wajah. Dibuat dari AKTING di gambar/daftar.py.
#[derive(Clone, Copy, Debug)]
pub struct Tokoh {
    pub lembar: Lembar,
    pub kepala: Kepala,
}

impl Tokoh {
    /// Ganti tumpuan tubuh dan wajah sekaligus dengan titik pada lembar.
    #[must_use]
    pub fn dari_titik(mut self, titik: (f32, f32)) -> Self {
        self.lembar = self.lembar.dari_titik(titik);
        self
    }

    /// Letakkan titik putar pada muka. Berguna untuk bidikan dekat.
    #[must_use]
    pub fn dari_kepala(self) -> Self {
        self.dari_titik(self.kepala.pusat.into())
    }

    /// Vektor dari titik pijak ke pusat wajah di dalam lembar.
    pub fn geser_kepala(self) -> [f32; 2] {
        let [x, y] = self.kepala.pusat;
        [x - self.lembar.ax, y - self.lembar.ay]
    }

    /// Tempel wajah sebelum proyeksi, kabur, dan perubahan kepekatan.
    /// Berikan nomor berbeda untuk setiap tokoh dalam satu frame SVG.
    ///
    /// ```
    /// use hypoverum::wajah::Raut;
    /// let mimik = Raut::Tawa.pada(5);
    /// assert_eq!(mimik.buka, 1.);
    /// ```
    pub fn taruh<'a>(
        self,
        ctx: &FFramesContext<'a, '_>,
        kam: &Kam,
        p: [f32; 3],
        opsi: Taruh,
        mimik: Mimik,
        id: u32,
    ) -> Svgr<'a> {
        taruh_dengan(ctx, kam, self.lembar, p, opsi, |s| {
            let kepala = Kepala {
                pusat: self.geser_kepala(),
                ..self.kepala
            };
            kepala.gambar(mimik, 2. * s * kepala.r, id)
        })
    }
}

impl Kepala {
    /// Gambar dalam ruang lokal lembar. Lebar tampak (satuan kanvas) mengatur
    /// banyaknya detail. Nilai id harus unik untuk setiap wajah dalam frame.
    pub fn gambar<'a>(self, mimik: Mimik, lebar: f32, id: u32) -> Svgr<'a> {
        let [x, y] = self.pusat;
        let grup = format!(
            "translate({x} {y}) rotate({}) scale({})",
            self.miring,
            self.r / 100.
        );
        svgr!(<g transform={grup}>{gambar::wajah(self, mimik, lebar, id)}</g>)
    }
}
