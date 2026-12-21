# Shot design and timing

## Matching an existing video

- Probe the reference's dimensions, rational frame rate and frame count. Map cuts and short
  transitions in source frames. Compare when each action starts, changes and ends.
- Extract consecutive frames around fast effects and cut boundaries. Sparse contact sheets
  can miss a sub-second reveal or conceal independent object motion. When frame rates differ,
  compare matching actions by elapsed time. Check text and logos at full size.
- Identify which motion belongs to the camera and which belongs to individual objects.
  A single transformed wall cannot reproduce cards separating at different depths. Use
  separate object poses and perspective projection for that effect. SVG skew is a 2D transform.
- Inspect supplied shader sources and existing project assets before approximating them.
  Matching an effect also requires its scene parameters, masks, lighting, colors and timing.
  Reuse existing vector wordmarks and logo animations when requested; enlarging a small
  raster logo or glyph atlas will not preserve their sharpness.
- When inserting a UI recording, review the selected range itself: stable window bounds,
  visible controls, and the requested interaction throughout. A recording made during window
  resizing may need a later crop. Keep playback speed consistent with the intended gesture.

## Pacing

At a steady tempo, one beat lasts `60 / BPM` seconds. Convert each boundary from
absolute time to frames to avoid cumulative rounding errors. Across camera cuts,
sample the same action timeline. Account for scene start times when using local frames.

Work back from the contact. At 30 fps, a reach that takes 0.2 seconds starts at
frame 84 for contact on frame 90. Cut straight to contact if the reveal is the point.

To hold a pose, sample the object's animation at the hold time. For footage, use
`frame.video_frame_at(ctx, file, source_seconds, fallback)` with a fixed source time
and handle a missing frame. Keep captions and audio on the running clock.
For a pause of N frames starting at H, sample frame H through H + N and resume
at H + N + 1 with pose H + 1. This adds N frames to the action. Extend the shot
if the ending must survive. To skip elapsed action instead, return to the live
clock and check the jump. Inspect the last moving frame, the hold and the first
resumed frame. Avoid skipping a step the viewer needs to verify.

Give stillness a purpose. Hold the evidence while the speaker corrects a claim or the
viewer compares two figures. Start the reading interval when the last digit and unit
settle. End it when motion, occlusion or the next label interferes. Play once at phone
size and check recall. Shorten the entrance first if the result disappears too soon.

## Mixed media

For a collage, keep the source scan, the annotation and the narration caption
separate. Group the scan and anything printed on it under the same transform.
Clip grain to the paper. Place an editorial callout above the treatment and keep
[spoken captions](captions.md#speech-across-cuts) on the video clock. Preserve
the source lettering when it is evidence. Compare the original with the encoded
crop at delivery size, especially dates, decimal points and attribution.

To give a cutout a stepped motion, sample its pose less often. At 30 fps this
example holds each pose for two frames, starting at local frame 5. The paper
moves two pixels per elapsed frame on average until it reaches its destination.

```rust
let start = 5;
let paper = (frame.index >= start).then(|| {
    let elapsed = frame.index - start;
    let pose = elapsed / 2 * 2;
    let x = 20 + 2 * pose.min(40);
    fframes::svgr!(<rect x={x} y="115" width="80" height="110" fill="#efcf99" />)
});
```

Insert `{paper}` inside the moving camera group. Sample the camera every frame.
At F5 through F10 the paper's local x positions are 20, 20, 24, 24, 28, 28.
Check against a landmark in that group. Screen positions can change even during
a hold. For one action across scenes, use `frame.global_index` and a global start
for both the visibility test and elapsed time. Keep real-time evidence on the
original clock. If the final pose falls between steps, set it explicitly at the
cue and allow time to read it.

Use a static scan when the surface stays still. For animated distortion, pass
the image to a [Skia shader](api.md#gpu-shaders-skia-backend) and bind the pose
time as a custom uniform if the texture must move in steps too. Check the target
renderer. Use a [3D texture](3d.md#composing-3d-with-the-rest-of-the-video) when
a page turns in perspective or passes behind another object.

## Layout

Keep captions and essential controls clear of platform overlays. For an initial portrait
layout, try the middle 84% of the width and the band between 12% and 78% of the height.
Check the destination app and the chosen profile. Anchor labels to moving objects and
keep narration captions in screen coordinates. If a label and caption compete, move the
label or defer it until the viewer has seen the action.

## Typography

Ship every font in `media/`. Check names, accents and units in the longest real line.
At 1920 × 1080, try 44 to 60 px for body text and 96 to 120 px for titles. Use the
profile's measured caption sizes for portrait work. Measure with `frame.text_width`
or wrap with `frame.text_break_lines`. Break at a phrase boundary before reducing size.
Cache measurements for repeated text.

## Color

Render the same frame with the camera, pose and materials fixed. Test
[light direction](3d.md#lighting-and-tone-mapping) before adjusting exposure or grading.
Compare a bright patch, a shadow and the detail that proves the claim. Check
adjacent frames for a jump in highlight position. Apply the grade to the image
layer and keep captions and color keys outside it. Compare the encoded colors
at both extremes of the moving background. Aim for text contrast of at least
4.5:1 and pair meaningful colors with a shape or name. Cache static blur and
shadow layers or use Skia for animated filters.

## Motion

Use the [animation API](api.md#animation) to choose how to store and sample the timeline.

Choose an easing from `fframes::animation::Easing`. Use a measured curve when matching a reference.

- `Easing::EaseOut`: entrances, slides, counters (fast, then it settles).
- `Easing::EaseIn`: exits.
- `Easing::EaseInOut`: camera moves, morphs, bars that grow.
- `Easing::Spring { mass, stiffness, damping }` when the movement should overshoot a little.
  Good values, inline or as constants:

```rust
const SPRING_SNAPPY: Easing = Easing::Spring { mass: 1.0, stiffness: 300.0, damping: 26.0 }; // UI-like, tiny overshoot
const SPRING_SOFT: Easing = Easing::Spring { mass: 1.0, stiffness: 150.0, damping: 18.0 };   // noticeable, friendly
const SPRING_BOUNCY: Easing = Easing::Spring { mass: 1.0, stiffness: 220.0, damping: 12.0 }; // playful, use rarely
```

For interface elements, try these starting values and check the action at playback speed.
- Enter with ease-out or a spring from a short distance (40-120 px) and fade in.
  Exit with ease-in, faster, to a shorter distance or just opacity.
- Stagger related items by 60-120 ms (lists, words, letters by 20-40 ms).
- Keep the line breaks fixed while animating a group. If text jumps, check whether
  a changing font size forced the line to wrap.
- Choose the transform origin at the point that needs to stay still. For a screen
  detail at source point `p`, use uniform scale `s` and translation `target - s * p`
  in the same coordinates. Include the crop origin in the mapping. Check the pointer,
  the control and the result at both ends. Keep the wider view if the result falls
  outside the crop.
- Stagger independent entrances when their order matters. Keep linked parts on
  the same clock. Check a loop across its wrap for a jump in position or speed.

### Recipes

Staggered entrance with timelines and easings inline in `svgr!`. The subtitle follows the
title by 90 ms. `svgr!` caches all four animations:

```rust
use fframes::{Transform, animation::Easing};

fframes::svgr!(
    <g>
        <g transform={frame.animate(fframes::timeline!(
            at 0.4, animate Transform::translate(0, 60) => Transform::translate(0, 0),
                Easing::Spring { mass: 1.0, stiffness: 150.0, damping: 18.0 },
        ))}
        opacity={frame.animate(fframes::timeline!(
            at 0.4 => 0.7, animate 0.0 => 1.0, Easing::EaseOut,
        ))}>
            <text x="160" y="420" font-family="DM Sans" font-size="120" fill="#fff">
                "Shader mode"
            </text>
        </g>
        <g transform={frame.animate(fframes::timeline!(
            at 0.49, animate Transform::translate(0, 40) => Transform::translate(0, 0),
                Easing::Spring { mass: 1.0, stiffness: 150.0, damping: 18.0 },
        ))}
        opacity={frame.animate(fframes::timeline!(
            at 0.49 => 0.79, animate 0.0 => 1.0, Easing::EaseOut,
        ))}>
            <text x="160" y="510" font-family="DM Sans" font-size="48" fill="#fff">
                "Made with fframes"
            </text>
        </g>
    </g>
)
```

Leave the spring's end time unspecified so it can settle naturally. Keep the attribute
expression as a direct `frame.animate(timeline!(...))` call so the optimizer recognizes it.
For starts or values that depend on item data, or animations outside this pattern (including
`animate_loop`), construct timelines once on `self`. Use cached `AnimationRuntime` values
for starts that change after construction or custom/subframe clocks. See `api.md` for the
optimizer's supported forms and timing boundaries.

## Transitions and text

Keep comparable values aligned. Use tabular figures or a monospace font and set
`text-anchor="end"` on the number. Keep the unit in a separate fixed position. If only
the threshold matters, animate the last few increments.

For a route, animate `stroke-dashoffset` along a path with a known length. Keep the
endpoint attached to the destination as the camera moves. For a change of location,
use [overlapping scenes](api.md#video-and-scene) when both views need to be visible.
Check for double labels and a dip in brightness during the overlap.

## Review checklist

- [ ] Check the opening, the result and the reaction with `strip`. Inspect consecutive
      frames around the fastest move with `frame` or `onion`.
- [ ] Check text against the brightest and darkest backgrounds at delivery size.
      Leave room for app controls. Keep the value and unit legible together.
- [ ] Verify that changes in hue, texture or scale preserve the meaning of the comparison.
- [ ] Play with sound. Check that an early cue leads to a visible source, a physical
      contact has one accent and a held reaction retains its intended pause.
- [ ] Review `inspect` diagnostics and [check the mix](audio.md#check-the-mix).
