# fframes API cheat sheet

For VTT/JSON subtitles, typed word metadata, reusable highlights and caching, see
[captions.md](captions.md). The `captions` feature adds SVG rendering; subtitle parsing
and media loading remain available without it.

In a local checkout, see `cargo-fframes/templates/lib_multi_scene.rs.tmpl` for scene
composition and `main_cpu.rs.tmpl` or `main_skia.rs.tmpl` in the same directory for
renderer setup. The CLI tests in `fframes/src/renderer/tests/preview_tests.rs`
include scene and media examples.

## svgr!

SVG markup with Rust in braces. An attribute takes a string, a number, a `Color`, a
`Transform` or an image `href()`. A child takes a `String` or `&str`, another `Svgr`, an
`Option<Svgr>` or a `Vec<Svgr>` (an iterator collected to a `Vec`). A number as a child does
not compile: write `{count.to_string()}`.

```rust
fframes::svgr!(
    <g transform={Transform::translate(x, y)} opacity={opacity}>
        // comments are `//` lines
        <rect x="0" y="0" width={w} height="80" rx="16" fill={ACCENT} />
        <text x="24" y="54" font-family="Inter" font-size="40" font-weight="600" fill="#fff">
            "Label: " {value.to_string()}
        </text>
        {items}   // Vec<Svgr>
    </g>
)
```

- Literal text children are quoted strings. `Svgr::empty()` renders nothing.
- Subtrees without `{}` are hashed at compile time and cached by the renderers: keep static
  decoration static, wrap an animated opacity around it. What sits under a `transform={..}`
  moves with it and is not cached, also when it comes from another `svgr!`.
- Gradients, clip paths, masks, filters go into `<defs>` like normal SVG and are referenced
  with `url(#id)`. Give ids unique names per component instance if repeated.
- Images: `href={self.media.logo_png.href()}` (field named after the file in `media/`), or
  `let Some(logo) = ctx.get_image("logo.png") else { return Svgr::empty() };` and
  `href={logo.href()}`. An attribute does not take an `Option`.

## Video and Scene

```rust
impl Video for MyVideo<'_> {
    const FPS: usize = 30;
    const WIDTH: usize = 1920;
    const HEIGHT: usize = 1080;
    const BACKGROUND_COLOR: Color = Color::BLACK;   // painted under every frame
    fn duration(&self) -> Duration<'_>;             // Seconds(f32), Frames(usize), FromAudio("f"), FromVideo("f"), Auto, a + b
    fn audio(&self) -> AudioMap<'_>;                // AudioMap::none() or tracks
    fn define_scenes(&self) -> Scenes<'_>;          // optional
    fn render_frame<'a>(&'a self, frame: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a>;
}

impl Scene for Intro<'_> {
    fn duration(&self) -> Duration<'_>;
    fn render_frame<'a>(&'a self, frame: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a>;
    fn overlap(&self) -> Overlap { Overlap::Previous(0.4) }  // optional overlap window
    fn audio(&self) -> AudioMap<'_> { .. }                   // optional, relative to the scene
}
```

- Scenes must be zero sized or fields of the video (`&self.intro`). Scene names in the CLI
  are the struct names (`Intro`, `IntroScene` both match `IntroScene`). Override
  `fn name(&self) -> &'static str` to name scenes yourself, e.g. one `Shot { kind }` struct
  used for every scene and still addressed as `Smooch@2s` in the CLI.
- `Overlap::Previous` starts the incoming scene early. Keep the overlap within the
  available preceding time. The first scene cannot overlap a previous one.
  At 30 fps, two 30-frame scenes with `Previous(0.4)` on
  the second occupy `0..30` and `18..60`. Local frame 0 of the second is global
  frame 18. Check the resolved ranges with `F timeline`.
- `ctx.render_scenes(&frame)` draws active scenes in order. An opaque incoming
  scene covers the first immediately. For a dissolve between opaque pictures,
  keep the outgoing picture opaque. Set the incoming group's opacity to
  `(frame.index as f32 / 12.0).min(1.0)` inside the second scene in this example.
  Check frames 18, 24 and 30 for the first picture, equal weights and the second
  picture. Fading both groups exposes the background. Draw shared captions once
  above the scenes. Schedule [audio fades](audio.md#pauses-and-transitions) separately.
- `frame.index` / `frame.seconds()` are scene relative inside a scene; `frame.global_index`
  is the video frame. `frame.scene_info(ctx)` gives the resolved range and index of the scene
  being rendered. `ctx.get_scene_info(&self.intro)` finds a scene by its address: for a scene
  that is used twice, or a zero-sized one, it can give the info of another entry.
- `ctx.current_video_size` is the output size (scaled by `--scale`); trees drawn at
  `WIDTH`x`HEIGHT` are scaled automatically.

## Animation

For a 2D map, call `Camera2D::fit_rect((x, y, w, h), (1080., 1920.), 0.)`
with a world rectangle and the portrait canvas size. Handle `None` for invalid
dimensions. Animate the camera first, then pass `camera.transform_at((540., 960.))`
to the map group's `transform`. Keep captions outside that group. For an inset,
use the inset size and center and clip the group to its viewport.

To repeat a whole visual group, give all its drawing functions the same local
`Frame`. Here a title plays at twice the speed in frames 30 through 119 of
the current scene.

```rust
let title = fframes::FrameSequence::new(30..120, 10..40).rate(2, 1).looping();
let overlay = title.frame(&frame).map(|local| self.title.render_frame(local, ctx));
// Insert {overlay} in the parent svgr! tree.
```

Both ranges include their start and exclude their end. The title samples
frames 10, 12, …, 38, then 10 again. Omit `.looping()` to stop at the end
of the source. The local frame keeps `global_index` and `fps`. Its `index`
can exceed `global_index`. Inside a scene, use `local.scene_info(ctx)`
for the start of the current occurrence. Schedule any audio separately.

For motion with fixed values, put `frame.animate(fframes::timeline!(...))` directly in the
`svgr!` attribute. The SVG macro lifts the timeline into a `lazy_static` animation, resolving
its easing runtimes once. It is fine to define the easing directly in the `timeline!` block;
named constants are optional.

```rust
use fframes::{Color, Transform, animation::Easing};

// keyframes: at START [=> END | , duration D], animate FROM => TO, EASING
fframes::svgr!(
    <g opacity={frame.animate(fframes::timeline!(
        at 0.0 => 0.3, animate 0.0 => 1.0, Easing::EaseOut,
    ))}
    transform={frame.animate(fframes::timeline!(
        at 0.0, animate Transform::translate(0, 60) => Transform::translate(0, 0),
            Easing::Spring { mass: 1.0, stiffness: 180.0, damping: 20.0 },
        at 2.5 => 2.8, animate Transform::translate(0, 0) => Transform::translate(0, -40),
            Easing::EaseIn,
    ))}>
        <rect x="160" y="240" width="600" height="120" rx="24"
            fill={frame.animate(fframes::timeline!(
                at 0.0 => 1.0, animate Color::hex("#fff") => Color::hex("#0ea5e9"),
                    Easing::EaseInOut,
            ))}
        />
    </g>
)
```

- Each keyframe can use an end time or a duration. Omit both to use the next
  keyframe's start or to let a final spring settle naturally.
- The optimizer recognizes an attribute block whose sole expression is
  `frame.animate(timeline!(...))` (also with `&timeline!(...)`). Use `i32`, `i64`, or `f32` literals or
  imported `Color` / `Transform` constructors for the animated values; the cached timeline
  cannot capture locals such as `self`, a loop index, or a runtime start time.
- This caching belongs to `svgr!`, not `timeline!` alone. Calls outside the macro, nested
  inside other expressions, and `animate_loop` do not use this optimization. For those,
  initialize `KeyFramesAnimation` fields once in the constructor and sample with
  `frame.animate(&self.animation)` / `frame.animate_loop(&self.animation)`. Data-dependent
  staggering can also build one timeline per item in the constructor. Camera parameters,
  shader uniforms and custom projection can consume these cached animations.
- Before the first keyframe the value is `from` (a rotation already has the pivot of `to`), after the last it stays at `to`.
- Prefer integer timelines when a coordinate should snap to whole pixels. Start with
  `animate 0_i64 => 1000` or `animate -24_i32 => 0`. An open final spring ends once the
  remaining motion always rounds to the target integer. This can shorten a loop without
  dropping a later bounce. One unit must map to one output pixel for pixel alignment.
  Keep floating-point values for subpixel motion, opacity, or scaled coordinates. Casting
  a sampled float to an integer leaves the timeline duration unchanged.
- Stored timelines also support `f64` and other types implementing `Animatable` with the
  required bounds; the inline optimizer supports the built-in forms listed above.
- When a start time changes after construction, use `frame.animate_runtime(AnimateRuntimeInput {
  on_second, from, to, animation_runtime: &self.runtime })`, with `self.runtime` initialized
  once using `AnimationRuntime::new(duration, &easing)`. Known item offsets belong in cached
  `timeline!` values, not per-frame runtime construction. For springs, an explicit duration
  caps the natural settle time; omit the end in `timeline!` to let the spring settle.
- For precomputed geometry, motion-blur subframes or a custom clock,
  `runtime.solve(&elapsed_seconds)` evaluates the same easing
  directly. Handle times before the start and after `get_duration()` explicitly: `Linear`,
  `Spring` and a diagonal `CubicBezier` (`x1 == y1` and `x2 == y2`) do not clamp them; the
  other bezier easings do. Use a custom curve only when the required motion is not represented
  by the available easings.
- Easing: `Linear`, `EaseIn`, `EaseOut`, `EaseInOut`, `CubicBezier(x1, y1, x2, y2)`, `Spring {..}`.
  Use the named ones and `Spring`; `design.md` says which fits where.
- `Transform { translate_x, translate_y, scale: Scale { x, y }, rotate, .. }`,
  `Transform::translate(x, y)`. Scale around a point by translating by `p * (1 - s)`.

### Matching a fractional-rate reference

`Video::FPS` takes an integer. To preserve elapsed time for a constant-rate source,
convert each zero-based source frame to seconds with `n as f64 * fps_den / fps_num`
using floating-point rates. Round each absolute time to the nearest project frame
for visual cues. Keep audio cues in seconds. For variable rates, use presentation
timestamps relative to the chosen origin.

At 24000/1001 fps, source frame 24000 occurs at 1001 s. At 24 fps that instant
falls on frame 24024. Keeping the same frame number would put the cue one second
early. Inspect the first and last sync points and any repeated or skipped poses.
Keep profile videos on their integer project clock. When supplying frames directly
to `Encoder::new_with_frame_rate`, use `FrameRate::new(24_000, 1_001)` for this
rate. Cut audio at `rate.sample_at(n, 48_000)..rate.sample_at(n + 1, 48_000)`.
This low-level API leaves the `Video` timeline and CLI clock unchanged.

## Text

```rust
use fframes::{BreakLinesOpts, FontQuery, TextAlign, TextOverflow};
let font = FontQuery { family: "Inter", size: 48, weight: 500, ..Default::default() };
let w: Option<usize> = frame.text_width(ctx, font, "Title");
// text_fit returns Option<Cow<str>>; svgr! needs a String or &str, so convert it
let fitted: String = frame
    .text_fit(ctx, font, long_title, 900, TextOverflow::Ellipsis)
    .map(|text| text.into_owned())
    .unwrap_or_else(|| long_title.to_owned());
// text_break_lines returns Option<Svgr>: a ready <text> with one <tspan> per line
let paragraph: Svgr = frame
    .text_break_lines(ctx, text, BreakLinesOpts {
        font, width: 900, x: 160, y: 400, align: TextAlign::Left, fill: "#0f172a", ..Default::default()
    })
    .unwrap_or_default();
```

The helpers take `&mut frame` and return `None` when the font is not loaded; use the same
family, size and weight in the `<text>` attributes. `text-anchor="middle"` centers on `x`.

Use `F fonts --json` to confirm the registered family, nominal weight and source.
To animate visible glyphs, apply `.map_letters(ctx, |fragment, outline| ...)` to a
single SVG text element. A ligature can occupy one fragment. Use the original
word times for captions. Inspect the final image when text is converted to paths.

## Media

- `include_media_dir!(pub struct MyMedia, "media")` embeds a folder; the path is relative to
  the Cargo workspace root, which in a generated project is the project folder. Call
  `MyMedia::prepare()` in `main.rs`. Fonts register by family name, audio decodes to mono;
  `include_media_dir!(pub struct MyMedia, "media", stereo)` keeps stereo files stereo.
- Large or stereo files: `let dir = MediaDirectory::read_folder("assets")?; let media = dir.process_media_source()?;`
  and combine providers with `CombinedMediaProvider::from([&static_media as &dyn MediaProvider, &media])`.
- Video frames: `frame.get_synced_video_frame(ctx, "clip.mp4", &SyncVideoFrameInput { start_from, looping, speed, editor_fallback_image })`
  (`speed: 2.0` plays twice as fast, `..Default::default()` keeps 1.0)
  returns an `Option`: `let Some(video_frame) = .. else { return Svgr::empty() };` then
  `let image = video_frame.into_image();` and `<image href={image.href()} .../>`.
  Bring the frame methods into scope with `use fframes::FFramesSyncedVideoFrame;`.
  The default CPU renderer and previewer resolve these images during `render_frame`.
  To reuse an image, keep its `ImageData` and build the `<image>` each frame. Keep
  `compile-time-svgtree` enabled for projects that retain SVG trees or use Skia.
  `start_from` is when the video starts on the timeline, not a position in the file.
- Footage: `Clip::new("IMG_0926.mov", 19.2..24.7)` is seconds 19.2 to 24.7 of the file,
  `Clip::new("cam.mp4", 0.0..)` the whole file (`.at(1.2)` starts it at 1.2 s of the scene, `.speed(1.5)`, `.reverse()`, `.looping()`).
  In a scene, `fn duration` returns `self.face.duration()` and `render_frame` takes
  `self.face.image(&frame, ctx)` (or `image_at_width(&frame, ctx, 440)` for a small picture in
  picture), an `Option<ImageData>` drawn as `<image href={image.href()} ...>` with any
  transform, filter, mask or shader. `{option_of_svgr}` in `svgr!` draws nothing for `None`.
  Put the voice of the clip into the scene's `audio` with `.offset(...)` into the audio file,
  so it moves with the scene. Cut a phrase by splitting the clip into two clips, never by
  cutting the file.
- One frame of a file: `frame.video_frame_at(ctx, "IMG_0926.mov", 21.0, None)` (seconds of the file).
- Subtitles: `ctx.get_subtitles("subs.vtt").and_then(|s| frame.get_subtitle_phrase(s))`.
- Audio spectrum: `frame.visualize_audio_frame(VisualizeFrameInput { audio, sample_size: SampleSize::S256, smooth_level: 4, window: Some(WindowFunction::Hann) })`.

## Lottie animations

To play a Lottie `.json` file, enable the `lottie` feature
(`fframes = { features = ["lottie"] }`) and put the file into the media folder, like an image.

```rust
use fframes::LottieOptions;

let confetti = frame.play_lottie(ctx, "confetti.json", LottieOptions {
    start: 1.5,          // second of the video or scene, nothing is drawn before it
    looping: true,       // without it the last frame stays
    x: 660.0,
    y: 240.0,
    width: Some(600.0),  // the height follows; give both to fit the file into a box
    ..Default::default()
});
fframes::svgr!(<svg ...>{confetti}</svg>)
```

`media.confetti_json.duration()` (a field of the `include_media_dir!` struct) gives the length
for `Video::duration`. Text layers, image layers, time remapping, blend modes and effects are
not drawn.

## GPU shaders (Skia backend)

`fframes::Shader` runs SkSL, or pasted Shadertoy GLSL, on the Skia GPU surface while the frame
is drawn. SVG transforms, clips, masks and opacity apply to the layer like to any element.

```rust
use fframes::{Shader, ShaderUniforms};

// once, in the constructor (the renderer compiles and caches it)
let aurora = Shader::sksl(include_str!("shaders/aurora.sksl"));   // half4 main(float2 coord)
let torus = Shader::shadertoy(include_str!("shaders/torus.glsl")); // void mainImage(out vec4, in vec2)

// in render_frame
let layer = self.aurora.draw(&frame, ShaderUniforms::new()
    .float("uSpeed", 0.6)
    .color("uTint", frame.animate(&tint)));
fframes::svgr!(<image href={layer.href()} x="0" y="0" width="1920" height="1080" />)
```

- Built-in uniforms when declared: `iResolution` (the `<image>` size), `iTime`, `iTimeDelta`,
  `iFrame`. Pass images with `.image("iChannel0", photo)` where `photo` comes from
  `ctx.get_image("photo.jpg")` (an `Option`: return `Svgr::empty()` when it is missing).
- Built-in names take precedence over user uniforms: `.float("iTime", t)` does not override
  the renderer's time. Declare a different name such as `uClock` for a continuous clock
  across cuts, source time, or time remapping. `iTime` uses the `Frame` passed to `draw`.
- `coord` starts at the shader image's top-left in its own units. `iResolution` is that
  image's width and height, not the full video or a bound texture's size. For a cropped
  card/window layer, pass its origin and the full viewport size separately when projecting
  in screen space. Child shaders sample source-image pixels with `.eval(...)`.
- A synced video frame is an image too, so shaders can process footage on the GPU, e.g. a
  green-screen key (bind the `SyncVideoFrameInput` to a variable first, the frame borrows it):

```rust
let input = SyncVideoFrameInput { start_from: 0., looping: false, ..Default::default() };
let Some(clip) = frame.get_synced_video_frame(ctx, "clip.mp4", &input) else { return Svgr::empty() };
let layer = self.chroma.draw(&frame, ShaderUniforms::new()
    .image("uSrc", &clip.into_image())
    .float2("uSrcSize", clip.width() as f32, clip.height() as f32));
```

```glsl
uniform float3 iResolution; uniform shader uSrc; uniform float2 uSrcSize;
half4 main(float2 coord) {
    half4 c = uSrc.eval(coord / iResolution.xy * uSrcSize);   // source pixels
    float a = 1.0 - smoothstep(0.06, 0.2, c.g - max(c.r, c.b)); // green dominance
    return half4(c.rgb * a, a);                                 // premultiplied
}
```
- SkSL follows GLSL ES 2: constant loop bounds, no `while`, no dynamic array indexing, no
  preprocessor. `Shader::shadertoy` expands simple `#define`s; rewrite macros with arguments
  and `texture()` calls.
- A compile error is logged once and the layer is skipped. Validate compilation with
  `fframes_skia_renderer::render::compile_shader(&shader)` when needed; do not add a test
  suite or test module for it.
- `inspect` checks the SVG tree without executing shaders. Also compile the effects, look
  at rendered frames, and check stderr for `fframes_skia_renderer` lines (a compile error, an
  unset uniform); a clean inspection alone
  does not establish that a shader ran correctly.
- Both Skia GPU and `SkiaCpuCtx` execute runtime shaders. The separate tiny-skia CPU backend
  draws nothing in their place. Use the GPU backend for the native preview and GPU validation.

## Rendering from code

```rust
let options = RenderOptions {
    media: Some(&media),
    frame_range: Some(10 * 30..20 * 30),     // optional: part of the video, audio cut to match
    scale_resolution: 0.5,                    // optional: half size
    audio_mix: AudioMixOptions::default(),    // limiter -1 dBFS, de-click fades
    default_font: "Inter",
    ..Default::default()
};
fframes::render("out.mp4", &video, fframes::cpu::CpuRenderingBackend::default(), &options)?;

// many frames quickly, and checks:
let mut previewer = fframes::Previewer::new(&video, &options)?;
let frame = previewer.timeline().resolve_frame("Intro@1.5s")?;
let (png, report) = previewer.render_inspected(frame, &mut fframes::CpuFrameRenderer::default())?;
png.save_png("intro.png")?;
let svg = previewer.svg(frame)?;
let problems = previewer.inspect(frame)?.diagnostics;
```

Skia: `SkiaFFramesRenderer::new_metal(&SkiaMetalCtx::new(W, H)?, SkiaPipelineConfig::default())`
(`fframes_skia_renderer` feature `metal`) or `new_vulkan` with `SkiaVulkanCtx` (feature
`vulkan`). `backend.frame_renderer()`
returns an `Option` of a renderer for single frames that matches the backend (Skia on the
GPU for Skia); `None` means the built-in CPU renderer.

The Skia backend picks the fastest way to hand frames to the encoder on its own: hardware
frames (`*_videotoolbox` encoders with `new_metal`; `h264_vulkan`/`hevc_vulkan` with
`SkiaVulkanCtx::new_shared_with_encoder` and the `vulkan-video` feature), else conversion to
the encoder's YUV format on the GPU, else on the CPU. `.frame_export(SkiaFrameExport::CpuConversion)`
on the renderer turns that off.

With `h264_vulkan` or `hevc_vulkan` hardware frames, call `.gpu_video_frames(true)`
on the renderer to let Skia draw eligible 8-bit NV12 frames without downloading
them. This is off by default because centered chroma sampling can change sharp
color edges. Unsupported formats and frames over budget still use CPU conversion.

## The project's command line

For a Skia project, enable `cli` and the platform feature (`metal` or `vulkan`)
on `fframes_skia_renderer`. Register the renderers before opening a GPU context.
The generated CLI then accepts `--renderer gpu`, `--renderer skia-cpu` and
`--renderer cpu` (tiny-skia). Use the Skia CPU mode to check Skia effects offline.

```rust
use fframes_skia_renderer::{SkiaPipelineConfig, cli::SkiaRenderers};

let args = fframes::cli::parse::<MyArgs>();   // only when the video uses flags of its own
let video = MyVideo::new(&media, &args.app.title);
fframes::cli::new(&video, options)
    .args(args)
    .renderers(SkiaRenderers::gpu(SkiaPipelineConfig::default()))
    .preview(fframes_native_player::cli_preview)
    .default_output("out.webm")
    .run()
```

## Gotchas

- Zero width/height rects and zero radius circles are invalid SVG and are skipped (inspect
  reports them): animate from `0.5`, not `0`.
- A panic in `render_frame` stops the render; the error names frame, second and scene.
- `font-weight` is a number from 1 to 1000 (`600`, `{weight}`) or `normal`/`bold`; a number
  outside that range is ignored. Unknown families fall back silently in the renderer,
  `inspect` reports "No match for ... font-family".
- `Color::TRANSPARENT` backgrounds need an alpha capable encoder and pixel format.
- Heavy filters (`feGaussianBlur`, `feDropShadow`) on animated subtrees are slow on the CPU
  backend: keep them static or use Skia.
- Durations from audio (`Duration::FromAudio`, `Eof`) need the file in the media provider;
  a missing file fails early with `CanNotProcessAudioDuration` (`RequiredAudioNotFound` when
  `RenderOptions::media` is `None`).

## Custom wgpu passes

Enable `wgpu` on `fframes`. On `fframes_skia_renderer`, enable `metal-wgpu` on
macOS or `wgpu` for Vulkan. Check for a shared device before drawing a layer.
When the device is unavailable, return pixels from the CPU path.

```rust
use fframes::wgpu;

let Some(gpu) = fframes::shared_gpu() else { return cpu_fallback() }; // CPU backend, editor
let texture = gpu.device().create_texture(&wgpu::TextureDescriptor {
    format: fframes::WGPU_LAYER_FORMAT, // Rgba8Unorm, premultiplied sRGB
    usage: fframes::WGPU_LAYER_USAGE | wgpu::TextureUsages::RENDER_ATTACHMENT,
    ..
});
let mut encoder = gpu.device().create_command_encoder(&Default::default());
// passes rendering into `texture`
fframes::finish_wgpu_layer(&mut encoder, &texture); // leaves it sampled, Skia adds no barrier
gpu.submit([encoder.finish()]);                     // under the backend's queue lock
let layer = fframes::wgpu_layer(&gpu, &texture);
svgr!(<image href={layer.href()} x="0" y="0" width="1920" height="1080" />)
```

- Render into the texture again only after the returned image is dropped. The backend has
  submitted the frame that samples it by then. Keep a pool (see `LayerTarget` in
  `fframes-three-d/src/gpu/mod.rs`) and drop its textures with the device: the GPU can still
  sample a texture after its image is dropped, and wgpu waits only for its own submissions.
- The texture is 2D with one layer and one sample. Other textures draw nothing.
- Keep per-device state in `gpu.state(|gpu| ..)`. It is dropped with the device. The
  shared Vulkan device belongs to wgpu and goes with the last wgpu object, so wgpu objects
  may outlive the backend context (`SkiaVulkanCtx`); they hold the GPU memory until then.
- Every Skia context then submits to the wgpu queue. The queue orders a layer before the
  frame that samples it. Submit only with `gpu.submit`, which holds the backend's queue lock.
- The tiny-skia CPU backend draws no wgpu layers. Test the CPU fallback separately.

## Editor bridge

`editor/editor-bridge/lib.rs` is the only glue the editor needs:

```rust
#![cfg(target_arch = "wasm32")]
use fframes_editor_controller::prelude::*;
use my_video::{MyVideo, MyVideoMedia};

impl_wasm_bridge_for!(MyVideo<'static>, MyVideoMedia);

lazy_static! {
    static ref MEDIA: MyVideoMedia = MyVideoMedia::prepare().expect("static media");
}

#[wasm_bindgen]
pub fn create_wasm_bridge() -> WasmBridge {
    console_error_panic_hook::set_once();
    WasmBridge::new(MyVideo { media: &MEDIA, title: "World" }, &MEDIA)
}
```

- Run `cargo check --lib --target wasm32-unknown-unknown` from the bridge crate.
- To expose the same arguments to the CLI and editor, enable `params` on both
  `fframes` and `fframes-editor-controller`. Pass `; params = VideoArgs, build = build_video`
  after the types in the macro, then return `WasmBridge::from_params(&MEDIA)`
  as a `Result<WasmBridge, JsValue>`. See the [editor inputs](../../../fframes-editor/README.md#define-editable-inputs).
- Anything renderer-only (`MediaDirectory`, `RenderOptions`, the Skia backend) must be behind
  `#[cfg(not(target_arch = "wasm32"))]`; the bridge builds the library with `default-features = false`.
- The editor cannot measure system fonts and decodes video frames through WebCodecs, so text
  helpers may return `None` and `get_synced_video_frame` falls back to `editor_fallback_image`.
