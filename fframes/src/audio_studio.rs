//! Optional production controls. The ordinary voice marker still keys the entire clip.
use std::ops::Range;

use serde::Serialize;

use crate::{AudioTimestamp, AudioTrack, Ducking, Effect, TrackMix, media::CaptionTrack};

/// Groups summed before the master limiter. Both kinds of effects share one stem.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize)]
#[serde(rename_all = "lowercase")]
pub enum Stem {
    Voice,
    Music,
    Ambience,
    Effects,
}

/// Editorial intent for a non-speech track. Untagged ducked beds default to music.
#[derive(Debug, Clone, Copy, Default, PartialEq, Eq, Serialize)]
#[serde(rename_all = "lowercase")]
pub enum SoundRole {
    #[default]
    Auto,
    Music,
    Ambience,
    Action,
    Accent,
}

/// Source-file seconds, independent of placement, trimming and playback rate.
#[derive(Debug, Clone, Default, PartialEq, Serialize)]
#[serde(rename_all = "lowercase")]
pub enum SpeechActivity {
    #[default]
    Clip,
    Detect(Vec<Range<f64>>),
    Manual(Vec<Range<f64>>),
}

/// Additional bell cut at full ducking depth. Does not alter the base gain.
#[derive(Debug, Clone, Copy, PartialEq, Serialize)]
pub struct DuckEq {
    pub hz: f32,
    pub db: f32,
    pub q: f32,
}

impl TrackMix {
    #[cfg(feature = "cli")]
    pub(crate) fn label_bed(&mut self, role: SoundRole) {
        if !self.voice && self.role == SoundRole::Auto {
            self.role = role;
        }
    }

    /// The stem receiving this track, including legacy voice and duck markers.
    pub fn stem(&self) -> Stem {
        if self.voice {
            return Stem::Voice;
        }
        match self.role {
            SoundRole::Music => Stem::Music,
            SoundRole::Ambience => Stem::Ambience,
            SoundRole::Auto if self.duck.is_some() => Stem::Music,
            _ => Stem::Effects,
        }
    }
}

impl<'a> AudioTrack<'a> {
    /// Place the audible source accent at a timeline second, even if the attack
    /// starts before zero. Pass offset and rate here, not as later overrides.
    pub fn contact(file: &'a str, at: f32, accent: f32, rate: f32, offset: f32) -> Self {
        let rate = rate.clamp(0.05, 20.);
        let offset = offset.clamp(0., accent.max(0.));
        let start = at - (accent.max(0.) - offset) / rate;
        Self::new(
            file,
            AudioTimestamp::Second(start.max(0.))..AudioTimestamp::Eof,
        )
        .offset(offset + (-start).max(0.) * rate)
        .rate(rate)
        .action()
    }

    /// An instrument stem or a complete music bed.
    pub fn music(mut self) -> Self {
        self.mix.role = SoundRole::Music;
        self
    }
    /// A continuing environment or room tone.
    pub fn ambience(mut self) -> Self {
        self.mix.role = SoundRole::Ambience;
        self
    }
    /// An action the audience needs to identify.
    pub fn action(mut self) -> Self {
        self.mix.role = SoundRole::Action;
        self
    }
    /// A supporting accent, eligible for removal during review.
    pub fn accent(mut self) -> Self {
        self.mix.role = SoundRole::Accent;
        self
    }

    /// Detect speech energy within one continuous take. Timed words lower the
    /// detection threshold for quiet syllables. Silence in held captions stays silent.
    pub fn speech(mut self, captions: Option<&CaptionTrack>) -> Self {
        let words = captions
            .into_iter()
            .flat_map(CaptionTrack::cues)
            .flat_map(|cue| &cue.words)
            .map(|w| w.start..w.end)
            .collect();
        self.mix.activity = SpeechActivity::Detect(words);
        self.voice()
    }

    /// Manually key ducking from source-file seconds without splitting the take.
    pub fn speech_ranges(mut self, times: impl IntoIterator<Item = Range<f64>>) -> Self {
        self.mix.activity = SpeechActivity::Manual(times.into_iter().collect());
        self.voice()
    }

    /// Fade a bell cut in and out with the speech envelope. Without an explicit
    /// duck setting the overall level stays fixed.
    pub fn duck_eq(mut self, hz: f32, db: f32, q: f32) -> Self {
        self.mix.duck.get_or_insert(Ducking {
            depth_db: 0.,
            ..Ducking::default()
        });
        self.mix.duck_eq = Some(DuckEq {
            hz,
            db: db.min(0.),
            q,
        });
        self
    }

    /// Local gain in seconds relative to the played clip. Ramps lie inside the interval.
    /// Place this before compression to control isolated peaks.
    pub fn ride(self, seconds: Range<f32>, db: f32, ramp: f32) -> Self {
        self.effect(Effect::Ride {
            start: seconds.start,
            end: seconds.end,
            db,
            ramp,
        })
    }

    /// Reduce sibilants above the split frequency, triggered by a linked peak detector.
    pub fn de_ess(self, hz: f32, threshold_db: f32, max_db: f32) -> Self {
        self.effect(Effect::DeEss {
            hz,
            threshold_db,
            max_db,
        })
    }
}
