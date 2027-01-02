//! Ganti arahan dan isi adegan contoh dengan daftar adegan dari narasi.
#[rustfmt::skip]
mod daftar;

use daftar::*;
use fframes::{
    AudioMap, Color, Duration, FFramesContext, Frame, Svgr, Video, media::CaptionTrack, svgr,
};
use inverium::{
    Arahan, Film, Kamera, Kuas, Lukisan, Nada, Panggung, Rangkaian, Saat, Sambung, pose_pada,
};

pub const WIDTH: usize = 2560;
pub const HEIGHT: usize = 1440;
/// Jumlah frame seluruh film, termasuk ekor suara.
const PANJANG: usize = 72;

const PENJAGA: &[(usize, Lukisan)] = &[
    (0, PENJAGA_DIAM),
    (12, PENJAGA_KEDIP),
    (14, PENJAGA_DIAM),
    (30, PENJAGA_TUNJUK),
];

pub struct Episode {
    pub adegan: Rangkaian<'static>,
    kuas: Kuas,
}

impl std::fmt::Debug for Episode {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("Episode")
    }
}

impl Episode {
    /// Sesudah narasi siap, baca `media/caption.json` dan pakai `Saat::Kata` sebagai pemicu.
    pub fn new(film: &Film) -> Result<Self, String> {
        film.periksa(SEMUA)?;
        let kata = CaptionTrack::from_json(r#"{"cues":[]}"#).map_err(|e| e.to_string())?;
        let kam = |x| Kamera { x, y: 540., zum: 1. };
        let mut halaman =
            Arahan::baru(Saat::Awal, "halaman", Sambung::Potong(kam(860.)), Nada::SENJA);
        halaman.tujuan = Some(kam(1060.));
        halaman.tahan = 6;
        Ok(Self {
            adegan: Rangkaian::susun(&kata, 0, PANJANG, &[halaman])?,
            kuas: Kuas::new(),
        })
    }

    /// Lapisan satu adegan, dari belakang ke depan. Letak dan kedalaman berasal dari daftar.rs.
    fn lapis<'a>(
        &self,
        ctx: &FFramesContext<'a, '_>,
        isi: &str,
        lokal: usize,
        p: &Panggung,
    ) -> Svgr<'a> {
        // Lukisan dibuat untuk kamera di tengah kanvas.
        let p = &Panggung::new(p.kamera, (960., 540.));
        match isi {
            "halaman" => svgr!(<g>
                {p.lukisan(ctx, HALAMAN_LANGIT)}
                {p.lukisan(ctx, HALAMAN_TANAH)}
                {p.lukisan(ctx, HALAMAN_GUDANG)}
                {p.lukisan(ctx, pose_pada(PENJAGA, lokal))}
                {p.lukisan(ctx, HALAMAN_PAGAR)}
            </g>),
            _ => Svgr::empty(),
        }
    }
}

impl Video for Episode {
    const FPS: usize = inverium::FPS;
    const WIDTH: usize = WIDTH;
    const HEIGHT: usize = HEIGHT;
    const BACKGROUND_COLOR: Color = Color::BLACK;

    fn duration(&self) -> Duration<'_> {
        Duration::Frames(self.adegan.panjang())
    }

    fn audio(&self) -> AudioMap<'_> {
        AudioMap::none()
    }

    fn render_frame<'a>(&'a self, f: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a> {
        let isi = self
            .adegan
            .pada(f.index)
            .lukis(&self.kuas, &f, ctx, |isi, lokal, p| {
                self.lapis(ctx, isi, lokal, p)
            });
        svgr!(<svg xmlns="http://www.w3.org/2000/svg" width={WIDTH} height={HEIGHT}
            viewBox="0 0 1920 1080">{isi}</svg>)
    }
}
