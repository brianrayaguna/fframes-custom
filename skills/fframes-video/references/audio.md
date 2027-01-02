# Sound for fframes videos

Before recording a full take, test the loudest phrase with the system audio playing.
Keep microphone and system audio separate when possible. Check each for clipping,
speaker bleed and a second copy of the same signal. Compare a visible action with
its sound near both ends of a long take. Check [sync drift](captions.md#speech-across-cuts)
before trimming.

Listen to the source and the encoded result at normal speed when audio is available.
Use the waveform to locate events. If playback is unavailable, report the measured
timing and leave judgments about clarity and balance open.

## Files

When available, search `projects/aset-bersama/katalog.html` by action or location.
Check `licenses/audio.md` in that collection for attribution. Audition candidates under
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

## Placing sound in space

`AudioTrack::pan` sets one value per track, clamped to −1 (left) through +1
(right). A centered mono source feeds both channels. For stereo, panning
attenuates the opposite channel. A hard pan can remove content recorded on
that side. `width(0.0)` folds stereo to mono and `width(1.0)` preserves stereo
width. On mono input, positive width adds a delayed, filtered side signal.

For distinct contacts, place separate cues at the audible events and pan each
from the listener's position. For one continuous moving source, keep a continuous
recording. If the pan must vary smoothly, prepare a stereo stem and load it with
`MediaDirectory` or embed it with the `stereo` option. Keep the dry source out
of the mix when the stem already contains it. The mixer does not derive pan,
distance attenuation or Doppler shift from a 3D camera. `rate` changes pitch
and duration together.

Use `audio at` to check placement and active tracks. Compare the decoded left
and right channels around the pass, then listen in mono for missing cues or a
second attack. A visual cut does not require restarting the sound.

## Timing an accent

In this checkout, `AudioTrack::contact("cup.wav", 3.4, 0.21, 2., 0.04)`
handles rate, offset and trimming an attack before time zero. Supply the final rate
and offset in the constructor. Changing either later moves the accent.

Measure times in seconds. For an accent at source time `A`, a source offset `O` and a
positive playback rate `R`, set the track start to `event_time - (A - O) / R`. Check that
the offset does not remove the accent. For a contact at 3.400 s with the accent at
0.210 s, offset 0.040 s and rate 2, start at 3.315 s. A negative start requires earlier
picture or a shorter lead. Keep the accent intact.

For a regular pulse, compute each target as `first + i * period` in seconds.
For a visible contact, use its presentation time. For a buildup, work back
from the audible resolution. In a reference, measure several accent times
minus their corresponding visual times. A repeated offset describes that
sequence. Check the sound source before applying any correction.

Place continuous sound in the video's `audio()` across scene changes.
Start an offscreen cue while the listener is still visible if it prompts a turn.
Let a line continue over the listener's reaction when that face explains the line.

For an intentional blackout, draw an opaque black rectangle inside the root SVG
over the picture for the chosen frame range. Keep any required captions above
it. Compare against the same mix with the picture held. Inspect the last lit
frame, both ends of the dark interval and the first returning frame. Check
the WAV and encoded audio through the gap, including the tail of the cue.

### Pauses and transitions

Choose the clock before splitting music. At normal speed, if the first range plays
source seconds 0 to 8 and the next starts at timeline second 10, use `.offset(8.)`
to resume the phrase or `.offset(10.)` to preserve sync with a running performance.
At rate `R`, the latter offset is the original offset plus elapsed timeline seconds
times `R`. Check the next downbeat and any visible playing gesture.

For a level change that the audience must hear, keep the source position continuous.
Try adjacent ranges at different `gain_db` values. Default de-click fades on cuts
and offsets can leave a brief dip. For a gradual change, overlap aligned copies
only during the ramp. Give the outgoing range a `fade_out` and the incoming range
a `fade_in` of that duration. Set `.fade_curve(FadeCurve::Linear)` on both for
identical, phase-aligned material. Equal-power fades can raise the midpoint of
correlated audio. Check the sum before, during and after the ramp in the WAV.
A spoken percentage on a volume control does not specify a gain in dB.

With `.voice()`, ducking follows the entire scheduled voice clip. For a continuous
take, use `.speech(Some(&captions))` or `.speech(None)` to detect speech by energy.
Override the key with `.speech_ranges([0.2..1.4, 3.1..5.])` in source seconds.
For Indonesian profiles use the [shared production module](../../../scripts/aset-bersama/audio/README.md#campuran-episode).
Verify the source position with `F audio at` on both sides.

Use `.ride(0.5..0.7, -3., 0.02)` before compression for a local gain change
in played seconds. Try `.de_ess(6500., -24., 3.)` for strong sibilants.
Use `.duck_eq(2800., -2., 0.85)` on a competing instrument for a bell cut keyed
by speech. Without a separate duck setting it leaves broadband gain unchanged.

With aligned stems, keep a common start and source offset. Mute one part at a time
under the voice. Avoid doubling the full mix with its stems. With only a stereo master,
choose a quieter passage or change the whole track's gain. A fade cannot create a
reverb tail. Use a recording that includes the decay.

Keep the attack of a short click intact. Fade the tail if it masks the next word.
Use `fade_in` and `fade_out` in seconds. Try `FadeCurve::EqualPower` for overlapping
unrelated clips and `FadeCurve::Exponential` for a long exit. Listen at the midpoint
for a jump in level. If the song already has a useful rest, keep one continuous track.

## Check the mix

Mark tracks with `.music()`, `.ambience()`, `.action()` or `.accent()`.
`F audio stems -o review` writes four synchronized stereo float WAVs before
limiting, the final master and a track manifest. Actions and accents share the
effects stem. All groups retain speech triggers and master gain. Choose a fresh
directory on each export. For untagged files use `--ambience room.wav,sea.wav`
or `--music bed.wav`. Untagged ducked tracks default to music.
The mix and stem writers stream blocks and switch to RF64 when the WAV size
exceeds the RIFF limit. Check RF64 support in the application receiving long takes.

```bash
F timeline                         # every track with its seconds, gain, fades, voice/ducked
F audio at 3314ms,3315ms,3.4s --json  # inspect the start and contact
F audio analyze                    # loudness report, per scene
F audio analyze --waveform w.png   # read the image: waveform, loudness curve, scene lines, cue ticks
F audio render Intro -o intro.wav  # audition one scene
```

In builds that report `sample`, clock times select the nearest mix sample.
Frame numbers, review timecodes, scene names and percentages select the first
sample of the resolved frame. At 24 fps and 44.1 kHz, frame 1 starts at sample
1837. At 30 fps,
`224ms` and `225ms` both fall in frame 6. At 48 kHz they select samples 10752 and
10800. Older builds report the frame start for both. Inspect the rendered WAV when
the CLI cannot distinguish those times.

The track list reports scheduled gain and source position. A track can contain silence.
At the first sample of a fade, an active track can also have zero gain. Inspect
the waveform and listen across the boundary.

For a stereo reference, compare the RMS levels of the difference `(L - R) / 2`
and the mono sum `(L + R) / 2` over the same interval at the source sample rate.
If the difference nearly vanishes, check the sum for rhythmic accents. Two
channels can carry almost identical audio. Neither measurement identifies a
muted instrument, a pan setting or a ducking processor.

Check the encoded mix in mono at low volume.
If a consonant disappears, mute the competing effect first and compare at the same level.

Use the profile or delivery specification for loudness. Without a target, start near
-14 LUFS integrated for web video. Check for clipping and unintended silence.
Measure true peak again after encoding and keep it below -1 dBTP. The sample limiter
alone cannot guarantee this.
