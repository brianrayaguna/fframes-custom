//! Caption: satu kelompok berisi satu atau dua kata yang muncul bersama saat kata pertama
//! diucapkan.
//!
//! Waktu kata berasal dari transkrip rekaman, dalam berkas JSON berisi `cues` dan `words`.
//! Metadata kata: `{"merah": true}` untuk kata penentu dan `{"besar": true}` untuk seruan.
//! Seruan perlu kelompok sendiri.
use crate::gerak::cepat;
use crate::panggung::Kanvas;
use fframes::captions::{CaptionClock, CaptionMode, CaptionRect, CaptionTrack, Captions};
use fframes::{FFramesContext, Frame, Svgr, svgr};

pub const FON: &str = "Montserrat";
pub const UKURAN: usize = 54;
pub const UKURAN_TEGAK: usize = 72;
/// Kata penentu.
pub const MERAH: &str = "#f01414";

pub struct Kata {
    isi: Captions,
    /// Awal tiap kelompok.
    mulai: Vec<f64>,
    bidang: CaptionRect,
    ukuran: usize,
}
impl std::fmt::Debug for Kata {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("Kata")
    }
}
impl Kata {
    /// `json` adalah isi berkas caption. Montserrat Black harus ada di `media/`.
    ///
    /// # Panics
    /// Jika isinya bukan caption yang sah.
    pub fn new(json: &str, kanvas: Kanvas) -> Self {
        Self::dari(
            &CaptionTrack::from_json(json).expect("berkas caption"),
            kanvas,
        )
    }
    /// Siapkan tata letak sekali. FFrames meratakan baris ke bawah.
    /// Sisakan ruang untuk pratinjau dua baris sebelum pemeriksaan lebar.
    pub fn dari(track: &CaptionTrack, kanvas: Kanvas) -> Self {
        let (ukuran, width, bottom, height) = if kanvas.lebar > kanvas.tinggi {
            (UKURAN, 1200., 1010., 90.)
        } else {
            (UKURAN_TEGAK, 860., 1404., 182.)
        };
        let bidang = CaptionRect {
            x: (f64::from(kanvas.lebar) - width) / 2.,
            y: bottom - height,
            width,
            height,
        };
        let isi = Captions::new(track.clone(), bidang)
            .font(FON, ukuran)
            .font_weight(900)
            .line_height(1.18)
            .outline("#000000", 6.)
            .mode(CaptionMode::Highlight)
            .clock(CaptionClock::Global);
        Self {
            bidang,
            ukuran,
            mulai: track.cues().iter().map(|c| c.start).collect(),
            isi,
        }
    }
    /// Gambar paling akhir, di atas semua peralihan.
    pub fn gambar<'a, 'ctx, 'media: 'a>(
        &'a self,
        frame: &mut Frame,
        ctx: &'ctx FFramesContext<'media, '_>,
    ) -> Svgr<'a> {
        self.isi.render_with(frame, ctx, |s, _| {
            let ada = |k: &str| s.word.metadata.get(k).and_then(|v| v.as_bool()).unwrap_or(false);
            // Seluruh kelompok membesar dari tengahnya dalam 0,1 detik.
            let u = self.mulai.get(s.word.cue_index).map_or(1., |m| (s.time - m) / 0.10);
            let k = 0.90 + 0.10 * cepat(u as f32, 0., 1.);
            let b = self.bidang;
            let (px, py) = (b.x + b.width / 2. - s.composition_rect.x, s.height() / 2.);
            let besar = if ada("besar") { 1.6 } else { 1. };
            let isi = if ada("merah") { MERAH } else { "#ffffff" };
            let t = format!("translate({px:.2} {py:.2}) scale({k:.4}) translate({:.2} 0) scale({besar})", s.width() / 2. - px);
            let teks = s.word.text;
            let y = self.ukuran as f32 * 0.35;
            svgr!(
                <g transform={t} font-family={FON} font-weight="900" font-size={self.ukuran} text-anchor="middle">
                    <text x="0" y={y} fill="#000000" stroke="#000000" stroke-width="12" stroke-linejoin="round">{teks}</text>
                    <text x="0" y={y} fill={isi}>{teks}</text>
                </g>
            )
        })
    }
}
