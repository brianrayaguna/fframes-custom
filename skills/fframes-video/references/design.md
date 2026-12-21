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

Track one detail through a change of angle. Check its size, screen position and distance
travelled over equal intervals. A second windup can turn one action into two. Preserve
a real stop or reversal when it explains the result. Compare with a direct cut before
adding blur, a flash or a dissolve.

Give stillness a purpose. Hold the evidence while the speaker corrects a claim or the
viewer compares two figures. Start the reading interval when the last digit and unit
settle. End it when motion, occlusion or the next label interferes. Play once at phone
size and check recall. Shorten the entrance first if the result disappears too soon.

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

Match the light and object colors first. Compare the same frame before and after grading.
Check highlights, shadow detail and the meaning of any color key. Reduce a
competing background color before increasing the subject's saturation. Pair color with
a shape or name when it carries information. Aim for text contrast of at least 4.5:1.
Check the moving background at its brightest and darkest. Cache static blur and shadow
layers or use Skia for animated filters.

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
- Animate transform and opacity. Animating font size or layout causes jitter.
- Scale from 0.9-0.96, not from 0. Rotation within ±6°.
- One focal movement at a time. Secondary elements move less and later.
- Loops (`frame.animate_loop`) for ambient motion: long (6-12 s), small amplitude.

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
use `Overlap::Previous(0.4)` only if the images need to coexist for 0.4 seconds.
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
