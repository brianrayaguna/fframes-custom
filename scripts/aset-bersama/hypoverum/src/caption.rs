//! Word captions: every word pops in when it is spoken and stays until its group ends.
//!
//! Word times come from the transcript of the recording, in a caption JSON file with
//! `cues` and `words`. Word metadata: `{"merah": true}` for the word that carries the
//! point, `{"besar": true}` for a shout; give a shout a cue of its own.
use crate::gerak::kunci;
use crate::warna::MERAH;
use fframes::captions::{CaptionClock, CaptionMode, CaptionRect, CaptionTrack, Captions};
use fframes::{FFramesContext, Frame, Svgr, svgr};

pub const FON: &str = "Montserrat";
pub const UKURAN: usize = 58;

pub struct Kata(Captions);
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
    /// Centre of the block on the picture; two lines fit.
    const BIDANG: CaptionRect = CaptionRect {
        x: 110.,
        y: 1290.,
        width: 860.,
        height: 150.,
    };
    fn gaya(c: Captions) -> Captions {
        c.font(FON, UKURAN)
            .font_weight(900)
            .line_height(1.18)
            .mode(CaptionMode::Reveal)
            .clock(CaptionClock::Global)
    }
    /// The words are measured in capitals, as they are drawn.
    pub fn dari(track: &CaptionTrack) -> Self {
        let cues = track.cues().iter().cloned().map(|mut c| {
            c.text = c.text.to_uppercase();
            for w in &mut c.words {
                w.text = w.text.to_uppercase();
            }
            c
        });
        Self(Self::gaya(Captions::new(
            CaptionTrack::new(cues).unwrap_or_else(|_| track.clone()),
            Self::BIDANG,
        )))
    }
    /// Draw it last, over every transition.
    pub fn gambar<'a, 'ctx, 'media: 'a>(
        &'a self,
        frame: &mut Frame,
        ctx: &'ctx FFramesContext<'media, '_>,
    ) -> Svgr<'a> {
        self.0.render_with(frame, ctx, |s, _| {
            let ada = |k: &str| s.word.metadata.get(k).and_then(|v| v.as_bool()).unwrap_or(false);
            let u = s.elapsed().unwrap_or(1.) as f32;
            let k = kunci(u, &[(0., 0.5), (0.034, 1.22), (0.05, 1.18), (0.085, 1.)]) * 0.95 * if ada("besar") { 1.6 } else { 1. };
            let isi = if ada("merah") { MERAH } else { "#ffffff" };
            let t = format!("translate({:.2} {:.2}) scale({k:.4})", s.width() / 2., s.height() * 0.5);
            let teks = s.word.text;
            let y = UKURAN as f32 * 0.35;
            svgr!(
                <g transform={t} font-family={FON} font-weight="900" font-size={UKURAN} text-anchor="middle">
                    <text x="4" y={y + 5.} fill="#000000" stroke="#000000" stroke-width="13" stroke-linejoin="round" opacity="0.5">{teks}</text>
                    <text x="0" y={y} fill="#000000" stroke="#000000" stroke-width="12" stroke-linejoin="round">{teks}</text>
                    <text x="0" y={y} fill={isi}>{teks}</text>
                </g>
            )
        })
    }
}
