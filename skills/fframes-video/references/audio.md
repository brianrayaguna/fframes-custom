# Sound for fframes videos

Listen to the source and the encoded result at normal speed when audio is available.
Use the waveform to locate events. If playback is unavailable, report the measured
timing and leave judgments about clarity and balance open.

## Files

When available, search `projects/geografi-assets/katalog.html` by action or location.
Check `licenses/audio.md` in that collection for attribution. The shared CC0 collection
at `projects/sfx/katalog.html` lists sources in `katalog.csv`. Audition candidates under
the actual narration. Copy only the selected files and retain their credits.

- Short SFX and music can live in `media/` (embedded, decoded at compile time; mp3, wav, flac,
  aac, ogg, m4a). Embedded audio is mono unless the macro gets the `stereo` option:
  `include_media_dir!(pub struct Media, "media", stereo)` keeps both channels (twice the size).
- Stereo music, voice-overs and anything large: a folder loaded at runtime keeps stereo:

```rust
let audio_dir = fframes::MediaDirectory::read_folder("audio")?;
let audio = audio_dir.process_media_source()?;
let media = fframes::CombinedMediaProvider::from([&static_media as &dyn fframes::MediaProvider, &audio]);
// RenderOptions { media: Some(&media), .. }
```

- Generating placeholder sounds without assets: `sox` (`sox -n pop.wav synth 0.08 sine 880 fade 0 0.08 0.07`)
  or `ffmpeg -f lavfi -i "sine=frequency=440:duration=0.2" tick.wav`. Mark these sounds as placeholders.

## Placing tracks

```rust
use fframes::{AudioMap, AudioTrack, AudioTimestamp::*, FadeCurve};

fn audio(&self) -> AudioMap<'_> {
    // Example timeline positions and measured source accents, in seconds.
    const PASS_AT: f32 = 1.200;
    const PASS_ACCENT: f32 = 0.975;
    const CONTACT_AT: f32 = 3.400;
    const POP_ACCENT: f32 = 0.085;
    AudioMap::from([
        AudioTrack::new("music.mp3", Second(0.)..Eof).gain_db(-18.).fade_in(1.5).fade_out(2.5)
            .fade_curve(FadeCurve::EqualPower).duck_under_voice(),
        AudioTrack::new("vo_01.wav", Second(0.6)..Eof).voice(),
        AudioTrack::new("vo_02.wav", Second(6.2)..Eof).voice(),
        AudioTrack::new("whoosh.wav", Second(PASS_AT - PASS_ACCENT)..Eof).gain_db(-10.),
        AudioTrack::new("pop.wav", Second(CONTACT_AT - POP_ACCENT)..Eof).gain_db(-12.).pan(0.3),
        AudioTrack::new("take.wav", Second(20.)..Second(24.)).offset(3.2),  // file 3.2s..7.2s
    ])
}
```

- Timestamps: `Second(f32)` (sample accurate), `Frame(n)`, `Time { minutes, seconds }`,
  `Eof` as the end (= play to the end of the file), `DurationOfAudio("f")`, and `+`/`-`.
- Scenes can have their own `fn audio` with times relative to the scene start: sounds move
  with the scene when durations change.
- Measure `PASS_ACCENT` and `POP_ACCENT` in the source files. Use the audible event
  that identifies the action. The largest waveform peak may belong to a different sound.
- Set voice level first. Match effects by ear under the actual voice. Check the
  result after ducking. A gain change alone cannot predict perceived loudness.
- `duck_under_voice()` = -12 dB, 0.2 s attack before the voice, 0.3 s hold, 0.8 s release,
  voice gaps under 0.8 s merged. `.duck(Ducking { depth_db: -15., ..Default::default() })` to tune.
- The default limiter controls sample peaks. Reduce competing tracks if overlaps
  flatten the voice. Check true peak after encoding.

## Timing an accent

Measure times in seconds. For an accent at source time `A`, a source offset `O` and a
positive playback rate `R`, set the track start to `event_time - (A - O) / R`. Check that
the offset does not remove the accent. For a contact at 3.400 s with the accent at
0.210 s, offset 0.040 s and rate 2, start at 3.315 s. A negative start requires earlier
picture or a shorter lead. Keep the accent intact.

Place a sound that spans scenes on the video timeline. One passing vehicle can cross
three camera angles with a single rise and fall. If a sound motivates a look, start it
while the listener is visible. Keep dialogue over a reaction when the face explains the
line. For rhythmic clicks, listen for equal intervals. Keep a visible switch or footfall
in sync even when it breaks the rhythm.

Ducking follows the scheduled voice range, including pauses inside a long file. To leave
a gap in the score, end the music phrase and resume with the next phrase using `.offset()`.
Listen to the last syllable and the room sound before adding an effect. A fade reduces
the recorded sound. A reverb tail requires audio that contains the decay.

Keep the attack of a short click intact. Fade the tail if it masks the next word.
Use `fade_in` and `fade_out` in seconds. Try `FadeCurve::EqualPower` for overlapping
unrelated clips and `FadeCurve::Exponential` for a long exit. Listen at the midpoint
for a jump in level. If the song already has a useful rest, keep one continuous track.

## Check the mix

```bash
F timeline                         # every track with its seconds, gain, fades, voice/ducked
F audio at 3314ms,3315ms,3.4s --json  # inspect the start and contact
F audio analyze                    # loudness report, per scene
F audio analyze --waveform w.png   # read the image: waveform, loudness curve, scene lines, cue ticks
F audio render Intro -o intro.wav  # audition one scene
```

In builds that report `sample`, clock times select the nearest mix sample.
Frame numbers, scene names and percentages select frame positions. At 30 fps,
`224ms` and `225ms` both fall in frame 6. At 48 kHz they select samples 10752 and
10800. Older builds report the frame start for both. Inspect the rendered WAV when
the CLI cannot distinguish those times.

The track list reports scheduled gain and source position. A track can contain silence.
Listen before, during and after the cue. Check the encoded mix in mono at low volume.
If a consonant disappears, mute the competing effect first and compare at the same level.

Use the profile or delivery specification for loudness. Without a target, start near
-14 LUFS integrated for web video. Check for clipping and unintended silence.
Measure true peak again after encoding and keep it below -1 dBTP. The sample limiter
alone cannot guarantee this.
