---
name: fframes-video
description: >-
  Create, edit, preview, debug and export programmatic videos with fframes in Rust.
  Use for motion graphics, explainers, promos, 3D animation, footage, captions,
  audio mixing and live review of fframes videos.
---

# Making videos with fframes

[fframes](https://github.com/dmtrKovalenko/fframes) renders a Rust video project one frame at a time.
Implement `Video` and return an SVG tree from `render_frame`. Use `svgr!` for markup,
`timeline!` for motion and `AudioMap` for sound. FFmpeg encodes the output.

Read [design](references/design.md) before planning shots. Use the [API guide](references/api.md)
for implementation, [audio](references/audio.md) for the mix, [captions](references/captions.md)
for timed text and [3D](references/3d.md) for camera projection and scene geometry.
Follow the selected production profile and the supplied reference for pacing, typography
and sound. Preserve intentional pauses, fast cuts and black frames.

## Plan the edit

1. Identify the audience, playback size and claim. Name the action or comparison that
   demonstrates it. Check the source of each figure and the rights to each asset.
2. Listen to the recording. Mark changes of intention, breaths and words that need emphasis.
   Try the music against that recording before assigning shots. Leave room for a reaction.
3. Sketch the setup and result. If both fit in one view, test the uninterrupted action first.
   Change the angle when it reveals an otherwise hidden detail. Carry a recognizable object,
   a look or a sound across the cut. Keep the camera still while the viewer reads a result.
4. Test the hardest join with its lead and reaction. Use the `editing-decisions` skill when
   available. Compare one change at a time. Check what becomes harder to follow if the
   transition, extra sound or explanatory text disappears.

Remove template logos, sample values, scene numbers and progress bars unless they belong
in the brief. If changing the title would make the sequence fit another subject, show a
specific action, location or consequence before adding decoration.

### Project files

Keep clip ranges, playback rates, animation, grading and the mix in Rust.
Store original assets in `media/`. Load timed captions and per-word metadata from VTT
or JSON through the same media provider.

- Do not write Python, shell or ffmpeg scripts that cut, join, retime or grade media, that
  generate Rust code or data tables, or that change the file after `F render` (remux, retag,
  replace the audio). Reading files to measure them (`ffprobe`, a sync offset) is fine.
- Group footage by action. Keep a continuous take together across phrases. `Clip::new("IMG_0926.mov", 19.2..24.7)`
  plays seconds 19.2 to 24.7 of the file. The scene's `fn audio` places the voice recorded
  with it, so picture and voice move together when an earlier scene changes. Inserts and
  picture in picture are clips of the same scene (`.at(1.2)`). `clip.image(&frame, ctx)` gives
  an image. Apply the crop, transform, filter, mask or shader there. To remove a
  phrase, split the clip into two clips. See `references/api.md`.
- Write measured values (the offset between a camera file and an audio recorder) as named
  constants with a comment that says what was measured and in which direction.
- Document any unsupported effect and the closest available result. Keep the final
  render reproducible in fframes.

## 1. Install

Rust from <https://rustup.rs>, then the system libraries ffmpeg is built with:

```bash
# macOS
brew install pkg-config ffmpeg x264 x265 opus nasm ninja
# Debian / Ubuntu
sudo apt-get install -y yasm nasm ffmpeg libx264-dev libx265-dev libopus-dev libclang-dev clang ninja-build libvpx-dev libasound2-dev
# Arch
sudo pacman -S ninja yasm nasm ffmpeg x264 x265 opus clang
```

Windows links a prebuilt FFmpeg 9 shared build instead (set `FFMPEG_DIR` to the unzipped
`ffmpeg-n9.0.2-39-g7adfbe40dc-win64-gpl-shared-9.0` build from BtbN/FFmpeg-Builds, add its `bin` to `PATH`,
install LLVM with `winget install LLVM.LLVM` and set `LIBCLANG_PATH`). Details are in the
fframes README.

## 2. Create a project

In the fframes repository, run `just new my-video` at the root and work inside
`projects/my-video/`. Run Cargo there. Save versioned exports in the project output folder
and link them in the local project catalog. Skip setup for existing projects.

For a standalone installation outside the repository, install or update `cargo-fframes`.

```bash
curl -fsSL https://raw.githubusercontent.com/dmtrKovalenko/fframes/main/scripts/new-video.sh | FFRAMES_REINSTALL=1 bash -s -- my-video --yes
```

Or use Cargo directly.

```bash
cargo install --locked cargo-fframes &&
  cargo fframes new my-video --format landscape --fps 30 --yes
```

Options: `--template single-scene|multi-scene`, `--format landscape|portrait|square|uhd`,
`--fps`, `--title`, `--backend`, `--dir`. The project depends on the fframes release that
matches the installed `cargo-fframes`; `--git` uses the repository's `main` branch instead. Always pass `--yes` so nothing waits for input.

Templates:
- `single-scene` (default): one scene. It adapts to every format. Start here for single-shot
  clips, title cards and portrait video.
- `multi-scene`: two scenes. Start here for anything with several scenes. It accepts only
  `landscape` and `uhd`.

Replace the template artwork and text with the project's assets.

The default Skia backend supports native preview on Metal (macOS) and Vulkan
(Linux and Windows). Use `--backend cpu` for a headless project without Skia.
Start `cargo build --release` early so dependencies compile while you work.

Use `cargo run --release -- <command>` for CPU and GPU work, including frame checks.
The generated project already configures fast release rebuilds. For repeated commands, use
the shell function `F` (short for fframes).

```bash
F() { cargo run --release -- "$@"; }
```

Invoke the function as `F frame 2s`. In a workspace, select the video with `-p <package>`;
add `--bin <name>` if it has several binaries. After building an edit, reuse the binary in
`target/release/` for further checks or runtime argument changes. Run Cargo again after source
or embedded-media edits. Use only the requested checks for a narrow text/layout change.
Broaden the review when timing, scenes or audio change.

To try title text in a generated project, run `./target/release/my-video frame 2s --title "Take two"`
with the project's binary name. Save the chosen title as the default in `src/main.rs` once.

## 3. Review the video

For framework and profile tests, generate synthetic media in a temporary directory.
Leave previous production workspaces, builds and exports untouched.

Play the export once at the intended size with sound. Check the action with captions hidden
and listen without picture for extra hits or clipped words. Inspect the last movement before
each suspect cut and the first movement after it. Compare the encoded result with the mix.
Report exactly which checks ran when playback is unavailable.

### Follow live preview comments

For live review, open the first cut with `F preview --json`. Start revisions
just before the change, for example `F preview 8.5s --json`. If a window cannot open,
show a strip. In the player, right-click to comment, right-drag to draw and press
Enter to submit.

During review, read stdout until the window closes. Include the final lines on exit. Each `fframes.review` line is a separate
comment, even on the same frame. Use its zero-based frame and inspect `image_path`
when present. Coordinates are video pixels from the top left. **Copy all** recovers
comments while the window is open if the stream is unavailable.

Act on clear edit requests as they arrive. Leave the current preview available during
review, then verify and reopen the revised cut.

### Check the revision

Match checks to the edit. Inspect the resulting PNGs.

- Use `F strip Intro -n 12` for pacing and layout. Set cell size with `--width`.
- Check details at full size with `F frame Intro@end`. Use `--crop x,y,w,h` for a close
  look and `--ids` to identify elements. Use `F onion "Intro@0..Intro@1s" -n 6` for motion.
- Run `F inspect` for layout and media errors. Before delivery, use `F inspect --pops`
  to find sudden changes. Check flagged regions against the intended cuts and entrances.
- Check stderr for shader errors, decode failures and backend fallbacks that `inspect`
  can miss. Use `-v` for encoder details or `-vv` for libav logs. Keep stdout available
  for `--json` by logging with `fframes::log`.
- For an encoded sample, `F render Intro --draft` renders one scene at half resolution.

### Addressing time

`120` (frame), `3.2s`, `500ms`, `1:05.5`, `50%`, `start`, `end`; scenes by struct name, `Intro`
(also matches `IntroScene`, case-insensitive), `#3` (scene index), `Intro[1]` (second scene of
that type); inside a scene `Intro@1.2s`, `Intro@12`, `Intro@50%`, `Intro@end`. Ranges: `a..b`
(end exclusive), `a..`, `..b`, `all`, or a scene name for the whole scene. Separate several
times with commas.

### All commands

| command | use it to |
| --- | --- |
| `timeline` | see scenes, durations, audio tracks and their mix settings |
| `inspect [RANGE] [--every 0.1s \| --all-frames] [--fail-on warning] [--pops]` | find problems without rendering pixels. `--pops` also finds elements that pop in or out |
| `strip [RANGE \| TIMES] -n N [--columns 4] [--width 480] [--crop x,y,w,h]` | review flow and motion in one image |
| `frame TIMES [-o dir] [--svg] [--crop x,y,w,h] [--zoom N] [--ids]` | full-size PNGs (and the laid-out SVG) of chosen frames, sharp crops, labelled elements |
| `onion RANGE -n N` | see a movement's trajectory and easing |
| `svg TIME` | read a frame's final SVG as text (positions, text, colors) |
| `preview [TIME] [--paused] [--mute] [--json]` | real-time window with sound and live review events |
| `render [RANGE] [-o out.mp4] [--draft]` | encode the video or a part of it (audio cut to match) |
| `audio analyze [RANGE] [--waveform w.png]` | loudness (LUFS), true peak, clipping, silence, per scene |
| `audio at TIMES` | inspect active tracks, source positions and gain at a sample |
| `audio render [RANGE] -o a.wav` | the mix as a WAV file |

### Browser editor

fframes also has a web editor with a timeline and scrubbing, useful when a person wants to
tweak a video interactively. It runs the video compiled to WebAssembly and needs Node.js plus
`wasm-pack`; the setup is the `editor/` folder of the hello-world example in the fframes
repository (<https://github.com/dmtrKovalenko/fframes/tree/main/examples/hello-world>).
Use `preview` for playback and the CLI for frame checks.

## 4. Writing the video

```rust
impl Video for MyVideo<'_> {
    const FPS: usize = 30; const WIDTH: usize = 1920; const HEIGHT: usize = 1080;
    fn duration(&self) -> Duration<'_> { Duration::Auto }            // sum of the scenes
    fn audio(&self) -> AudioMap<'_> { AudioMap::none() }              // see references/audio.md
    fn define_scenes(&self) -> Scenes<'_> { Scenes::from(vec![&self.intro as &dyn Scene, &self.main]) }
    fn render_frame<'a>(&'a self, frame: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a> {
        fframes::svgr!(<svg xmlns="http://www.w3.org/2000/svg" width={Self::WIDTH} height={Self::HEIGHT}>
            <rect width={Self::WIDTH} height={Self::HEIGHT} fill={BACKGROUND} />
            {ctx.render_scenes(&frame)}
        </svg>)
    }
}
```

- Inside a scene `frame.seconds()` counts from the scene start.
- Default to `frame.animate(fframes::timeline!(...))` directly in `svgr!` attributes for
  motion with fixed values. `svgr!` lifts these animations into cached statics. Define easings
  inline in the timeline, including `Easing::Spring { mass: 1.0, stiffness: 180.0, damping: 20.0 }`;
  named easing constants are optional. Leave the end time off a spring so it settles on its own.
- For dynamic values or calls outside that optimized pattern (including `animate_loop`),
  construct timelines once on `self` and sample them by reference. Use cached
  `AnimationRuntime` values for starts that change after construction or custom/subframe
  clocks. Camera parameters and shader uniforms can use these APIs too. Do not duplicate
  springs or tween interpolation. See `references/design.md` and `references/api.md`.
- Markup without `{}` is cached across frames. Keep decoration literal and put an animated
  opacity on a wrapping `<g opacity={..}>`. Everything under a `transform={..}` is drawn again
  in every frame. Write a transform that never changes as a literal to keep the cache.
- `render_frame` runs for every frame on several threads: no panics, file reads or heavy work
  in it. Prepare data in the constructor or a `OnceLock`. Media lookups return `Option`. Fall
  back to `Svgr::empty()` instead of `expect`.
- Put every font file in `media/` and refer to it by family name, with a numeric
  `font-weight`.
- Measure text rather than guess: `frame.text_width`, `frame.text_fit(.., TextOverflow::Ellipsis)`,
  `frame.text_break_lines` for paragraphs. `inspect` catches text leaving the canvas, not text
  leaving its own box, so check boxes in a `frame` PNG.
- For subtitles or timed lyrics, read `references/captions.md`: a VTT or JSON track in
  `media/`, one `Captions` component kept on the video, `metadata.typed::<T>()` for
  per-word effects. Never parse JSON or rebuild tracks per frame.
- Camera or phone footage plays through `fframes::Clip` inside scenes (see the rules at the
  top). `frame.video_frame_at(ctx, file, seconds, None)` is one frame of a file (a freeze frame).
- GPU shaders (SkSL or Shadertoy GLSL) run on the Skia backend through `fframes::Shader`. They
  take images and synced video frames as input (green-screen keying, color grading). See
  `references/api.md`.
- 3D shots (products, devices, logos in a material, camera moves through a set) come from
  `fframes::three_d` (feature `3d`), a three.js style scene graph that renders into an `<image>` with SVG below
  and above it. Build the scene once, pose it per frame. See `references/3d.md`.

## 5. Sound

Put audio files in `media/` (compiled in, mono unless `include_media_dir!(.., "media", stereo)`)
or load a folder at runtime with `MediaDirectory`, then place them:

```rust
AudioMap::from([
    AudioTrack::new("music.mp3", Second(0.)..Eof).gain_db(-18.).fade_in(1.).fade_out(2.).duck_under_voice(),
    AudioTrack::new("vo.wav", Second(0.6)..Eof).voice(),
    AudioTrack::new("whoosh.wav", Second(3.1)..Eof).gain_db(-8.),
])
```

Place the audible accent using the [source offset and playback rate](references/audio.md#timing-an-accent).
Use `F audio at 3.1s` to identify active tracks. Use `F audio analyze --waveform w.png` to
check the mix against the delivery target. Listen for masked words and repeated cues in the export.

## 6. Deliver

For a final export, run `F render -o out.mp4` and verify the streams and duration with
`ffprobe -v error -show_entries stream=codec_type,width,height,nb_frames,duration out.mp4`.
Report the output path and duration.

## Troubleshooting

- If a frame panics, rerun the failing command with `RUST_BACKTRACE=1` and check the
  first function of the video's source on the stack.

- Build fails in `ffmpeg-sys-fframes`: a system library from step 1 is missing (`nasm`,
  `pkg-config`, the codec `-dev` packages).
- Build fails in the Skia bindings (`skia-bindings`) with bindgen or libclang errors (Skia
  is only compiled from source when no prebuilt matches, e.g. `metal` and `vulkan` together): point `LIBCLANG_PATH` at a
  working libclang (on macOS Xcode's:
  `export LIBCLANG_PATH=$(xcode-select -p)/Toolchains/XcodeDefault.xctoolchain/usr/lib`).
- Skia bindings fail to compile on macOS 27 / Xcode 27 with ``cannot find type `_Traits` ``
  in `std___hash_table___node_allocator`: only happens when Skia is compiled from source (the
  prebuilt binaries ship their bindings). `skia-bindings` 0.153.3 lacks the bindgen rule
  (rust-skia [#1335](https://github.com/rust-skia/rust-skia/pull/1335)); use one GPU backend so
  the prebuilt download matches, or patch a copy of `skia-bindings-0.153.3` (add
  `"std::__hash_table.*",` after `"std::__tree.*",` in `OPAQUE_TYPES` in
  `build_support/skia_bindgen.rs`) through `[patch.crates-io]`.
- ``can't find crate for `fframes_media_dir_macro` `` on macOS 27 while the file exists: the
  proc macro was linked by an older Rust whose output the macOS 27 loader rejects (a "LINKEDIT
  string pool" error). Update Rust (`rustup update`; 1.98 works) and rebuild.
- Text renders in the wrong font or not at all: `inspect` shows "No match for ... font-family";
  add the font file to `media/` and use its exact family name.
