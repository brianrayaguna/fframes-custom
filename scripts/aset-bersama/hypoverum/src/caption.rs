//! Captions: a cue holds one or two words that appear together when the first is spoken.
//!
//! Word times come from the transcript of the recording, in a caption JSON file with
//! `cues` and `words`. Word metadata: `{"merah": true}` for the word that carries the
//! point, `{"besar": true}` for a shout; give a shout a cue of its own.
use crate::gerak::keluar;
use crate::kamera::Kanvas;
use crate::warna::MERAH;
use fframes::captions::{CaptionClock, CaptionMode, CaptionRect, CaptionTrack, Captions};
use fframes::{FFramesContext, Frame, Svgr, svgr};

pub const FON: &str = "Montserrat";
pub const UKURAN: usize = 54;

pub struct Kata {
    isi: Captions,
    /// Start of every cue.
    mulai: Vec<f64>,
    bidang: CaptionRect,
}
impl std::fmt::Debug for Kata {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str("Kata")
    }
}
impl Kata {
    /// `json` is the text of the caption file. Montserrat Black must be in `media/`.
    ///
    /// # Panics
    /// When the file is not a valid caption track.
    pub fn new(json: &str) -> Self {
        Self::dari(&CaptionTrack::from_json(json).expect("caption file"))
    }
    /// Centre of the block on the picture; two lines fit on 9:16, one on 16:9.
    fn bidang(k: Kanvas) -> CaptionRect {
        let datar = k.lebar > k.tinggi;
        let width = if datar { 1200. } else { 860. };
        CaptionRect {
            x: (f64::from(k.lebar) - width) / 2.,
            y: if datar { 920. } else { 1290. },
            width,
            height: if datar { 90. } else { 150. },
        }
    }
    fn gaya(c: Captions) -> Captions {
        c.font(FON, UKURAN)
            .font_weight(900)
            .line_height(1.18)
            .mode(CaptionMode::Highlight)
            .clock(CaptionClock::Global)
    }
    pub fn dari(track: &CaptionTrack) -> Self {
        Self::untuk(track, Kanvas::TEGAK)
    }
    /// Captions placed for `kanvas`.
    pub fn untuk(track: &CaptionTrack, kanvas: Kanvas) -> Self {
        let bidang = Self::bidang(kanvas);
        Self {
            bidang,
            mulai: track.cues().iter().map(|c| c.start).collect(),
            isi: Self::gaya(Captions::new(track.clone(), bidang)),
        }
    }
    /// Draw it last, over every transition.
    pub fn gambar<'a, 'ctx, 'media: 'a>(
        &'a self,
        frame: &mut Frame,
        ctx: &'ctx FFramesContext<'media, '_>,
    ) -> Svgr<'a> {
        self.isi.render_with(frame, ctx, |s, _| {
            let ada = |k: &str| s.word.metadata.get(k).and_then(|v| v.as_bool()).unwrap_or(false);
            // The whole cue grows around its centre within three frames.
            let u = self.mulai.get(s.word.cue_index).map_or(1., |m| (s.time - m) / 0.10);
            let k = 0.90 + 0.10 * keluar(u.clamp(0., 1.) as f32);
            let b = self.bidang;
            let (px, py) = (b.x + b.width / 2. - s.composition_rect.x, b.y + b.height / 2. - s.composition_rect.y);
            let besar = if ada("besar") { 1.6 } else { 1. };
            let isi = if ada("merah") { MERAH } else { "#ffffff" };
            let t = format!("translate({px:.2} {py:.2}) scale({k:.4}) translate({:.2} {:.2}) scale({besar})", s.width() / 2. - px, s.height() * 0.5 - py);
            let teks = s.word.text;
            let y = UKURAN as f32 * 0.35;
            svgr!(
                <g transform={t} font-family={FON} font-weight="900" font-size={UKURAN} text-anchor="middle">
                    <text x="0" y={y} fill="#000000" stroke="#000000" stroke-width="12" stroke-linejoin="round">{teks}</text>
                    <text x="0" y={y} fill={isi}>{teks}</text>
                </g>
            )
        })
    }
}
