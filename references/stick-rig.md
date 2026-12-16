# Stick rig and scene anatomy

Every `templates/scene.html` in the stickman family is one standalone file: a shared core (rig, lettering, timing, contract) followed by the style's own scene script. Nothing is loaded from the network, so renders are reproducible offline.

## Contract (from `deterministic-canvas-engine`)

- One `<canvas id="stage">`. `?aspect=16:9` gives 1920×1080, `?aspect=9:16` gives 1080×1920.
- `window.__scene = { duration, fps, width, height, renderAt(t), ready, events, texts(t) }`, plus style extras (`strokes`, `shots`, `words`, `captionGroups`).
- `renderAt(t)` is a pure function of `t`: no `Date.now()`, no `Math.random()` (use `mulberry32(seed)` or `rnd(seed)`), no state carried between frames. Physics is re-integrated from a fixed start time at a fixed step (1/120 s) every frame.
- Without `?capture=1` a requestAnimationFrame loop previews in real time; with it the page waits for the renderer.
- `events` = `[{t, sfx, gain}]` for `sound-design-mix`; `texts(t)` lists every text box drawn at `t` for safe-area and overlap QA.

Render: `python3 render_scene.py scenes/s01.html --aspect 16:9 --fps 30 --out out/s01-16x9.mp4` (see `video-assembly-render`).

## Code map (top of file to bottom)

| Block | What it gives you |
|---|---|
| `Q, ASPECT, PORTRAIT, W, H, SAFE` | URL parameters, frame size, safe area per aspect |
| `mulberry32, rnd` | seeded randomness |
| `clamp, lerp, inv, E, seg, spring, mix, track, shotAt` | timing: easings, segment progress, damped overshoot, keyframe tracks, shot lookup |
| `ik2` | two-bone IK; clamps unreachable targets instead of stretching bones |
| `ink, jitterPts, smoothPath, partial, dense, arcPts, curve, arrow` | round-capped strokes with stable seeded wobble; partial drawing for draw-on |
| `GLY, layoutText, letters, textWidth` | original monoline stroke font (A–Z, 0–9, punctuation) with pen-order progress, outline, shadow, condense (`sx`), tracking, wobble, tilt, bounce |
| `POSE, poseMix, gait` | pose library and a non-sliding walk/run generator |
| `drawFigure, drawFace` | the rig: returns joint positions (`hip, neck, head, hands, feet`) so props can attach |
| `grainCanvas` | pre-baked seeded film grain |
| `boot(S)` | installs `__scene`, the preview loop and the text registry |

## Rig units

Torso (hip to neck) = 1 unit; `s` = pixels per unit. Thigh and shin 0.6 each; upper arm 0.56, forearm 0.52; head radius 0.3 (default) to 0.62 (meme heads). Ground contact `y` is under the hip; standing feet are at +1.16 units below the hip. Poses give hand and foot targets relative to the hip in units, +x = facing direction (`dir: 1` right, `-1` left).

```js
drawFigure(ctx, { x, y, s: 120, dir: 1, pose: poseMix('stand', 'point', seg(t, 2.0, 2.4, E.back)),
  face: { eyes: 'wide', mouth: 'o', brow: .6 }, ink: '#1C1C1E', lw: 120 * .07 });
```

Pose fields: `lean` (radians, forward), `tilt` (head), `lh, rh, lf, rf` (targets), `drop` (crouch), `bob` (gait). Mix any two poses with `mix(a, b, u)`; mixing is per-number, so poses blend smoothly.

Face fields: `eyes` dot/wide/squint/closed/x, `brow` −1 (angry) … +1 (worried), `mouth` flat/smile/grin/frown/o/open/wavy/teeth, `open` 0–1, `look` [x, y], `side` 0 (front) … 1 (profile), `sweat`, `blush`. Pass `face: null` for faceless figures.

## Locomotion

Use `gait(phase, {stride, lift, arm, run})`. The stance foot moves backwards at the stride rate, so feet do not slide if the hip advances `stride × s` pixels per cycle: compute `phase = distanceTravelled / (stride × s)`. For start/stop, ease the distance, not the phase. Runs: `run: 1`, stride 1.3–1.6. Full walk-cycle theory (contact, down, passing, up), weight shift and turn-arounds: `walk-cycle-character-motion`.

## IK contact recipes

- Hand on an object: compute the object's grip point in world space, convert to hip-relative units `[(gx - hipX) / s * dir, (gy - hipY) / s]`, put it in the pose. `ik2` keeps bone lengths, so if the target is out of reach the arm points at it fully extended — move the hip closer instead.
- Sitting: use `POSE.sit` and set the ground `y` so the hip sits on the seat (`seatY + 1.16 s - 0.0 s`), feet on the floor via `lf/rf` targets.
- Pushing: lean 0.4–1.0, rear foot back (−0.6), hands at the contact surface.

## Adding a beat

1. Add its time window and cues at the top (keep every timing number in one table).
2. Write a `drawX(t)` that returns early when `t` is outside its window.
3. Use `seg()` for eased progress, `spring()` for arrivals, `letters(..., {prog})` for lettering draw-on.
4. Add `events` entries for every audible moment, at the frame the action lands, not when it starts.
5. Screenshot both aspects at the beat's start, middle and end; check `texts(t)` against `SAFE`.
