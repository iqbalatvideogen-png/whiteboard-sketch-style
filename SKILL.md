---
name: whiteboard-sketch-style
description: >-
  Produces live-sketch whiteboard explainers where one visible pen draws every stroke in order on a
  clean white board: stick figures, props, hand-lettered labels, arrows and loops, plus believable
  on-screen edits (caret text edits, a marquee selection with handles, a real drag-and-drop). Enforces
  a single-pen schedule (no two strokes at once) through a stroke ledger and a checker script, keeps
  one grey handwritten caption line, and ships a runnable deterministic Canvas2D scene in 16:9 and
  9:16 with pen cursor, pen lifts and travel, and variations (blackboard chalk, blueprint, notebook,
  marker colour). Use when the user asks for a "whiteboard animation", "whiteboard explainer",
  "drawing animation", "hand-drawn explainer where the pen draws", "VideoScribe-style video",
  "sketch-as-you-talk", "doodle video with a pen", or "live sketch explainer".
---

# Whiteboard sketch animation

Makes the viewer watch an idea being drawn. One pen, visible at all times, draws each stroke in a believable order and speed, edits labels as the narration changes its mind, and drags drawings into place. The single-pen rule is what makes the illusion work: two lines growing at once instantly reads as a computer.

## When to use

- Explainers where the process of drawing builds understanding: frameworks, loops, before/after, step lists, simple systems.
- Corporate training, onboarding, teacher-style lessons, productivity and study tips.
- Long-form (5–15 min) and 30–60 s Shorts with a calm, crafted feel.

## When not to use

- Elements should just appear on the word, with no visible pen: use `stickman-minimal-style`.
- A presenter character speaking to camera: use `stickman-talking-host-style`.
- Diagram-heavy system architecture: use `bytebytego-system-design-style`.
- Equations and proofs: use `3blue1brown-style` or `manim-animation-engine`.

## Inputs

Ask once; default the rest.

| Input | Default |
|---|---|
| Topic, takeaway, audience | required |
| Format and length | 16:9, 4–8 min; 9:16 cut-down |
| Voice | own voice or ElevenLabs via `voiceover-direction`, preset "Technical tutorial" warmed with `[warmly]` (140–150 WPM) |
| Board look | White board (Variation 1) |
| Pen | marker cursor (Variation pens: marker, pencil, chalk) |
| Edits wanted | at least one label edit and one drag per 2 minutes |

## Workflow

1. **Contract and gates.** Project folder per `video-explainer`; approvals in order: topic → research direction → outline → script → voice sample → style + animated sample → first full scene → full production. Log each in `brief.md` `## Decisions`.
2. **Script for drawing.** In `retention-scriptwriting`, write so the drawing has time: one drawable noun per sentence, and a 0.3–0.6 s breath after each sentence that introduces a new drawing. Mark edits explicitly in the script: `[EDIT label: 50→25]`, `[DRAG break → slot]`.
3. **Voice** (sample 20–30 s, then full). Align to `voice/words.json`.
4. **Stroke plan.** For each scene write the draw queue in order: groups (`desk`, `worker`, `label`…), each with a cue word. Estimate draw time: path length ÷ speed (lines 1600 px/s, lettering 820 px/s at 1080p, ×1.25 in 16:9 and ×1.45 in 9:16 for larger drawings) + 0.12 s lift and travel per stroke. If a group cannot finish before the next cue, simplify the drawing or move the cue; never run two pens.
5. **Build the scene** from `templates/scene.html`: `addPath`/`addText` push strokes into `QUEUE`; `flush()` schedules them back to back after their cue; edit and drag operations are scheduled after the pen is parked. The ledger is exported as `window.__scene.strokes`.
6. **Check the schedule.** Dump the ledger with Playwright (`page.evaluate("window.__scene.strokes")`) into `review/strokes.json`, then run `python3 scripts/check_stroke_schedule.py review/strokes.json --duration 20 --cues storyboard/stroke-cues.json`. Exit 0 is required before rendering.
7. **Style sample** (10–20 s both aspects) → approval → first scene → full production. Render each scene with `render_scene.py`, mix with `sound-design-mix`, assemble with `video-assembly-render`, review with `video-quality-review`.

## Style bible

**Board and ink**

| Role | Hex |
|---|---|
| Board | `#FEFEFC` |
| Ink (marker black) | `#1E1E1E`, line width 4.6 px at 1080p |
| Accent (red marker) | `#D9453B`: corrections, one key number per scene |
| Secondary | `#8C8C8C`: dashed guides, placeholders |
| Caption | `#565656`, handwritten caps 26–30 px (16:9) / 34–40 px (9:16) |
| Selection | `#2F7BEF`, 2 px dashed marquee, 8 square handles 14 px |

**The pen.** Drawn every frame: at the stroke tip while drawing; lifted (raised 10 px, shadow drops away) while travelling between strokes; parked at the board edge when edits or drags happen. Lift-and-travel between strokes takes 0.04 s + distance ÷ 4200 px/s, capped at 0.34 s. Each stroke uses an ease-in-out on its own progress so lines start and end slowly like a real hand.

**Stroke order.** Figures: head, torso, arms, legs, face last. Props: outline, then details. Text: letter by letter in pen order, left to right. Arrows: shaft then head. Never draw a figure's face before its head.

**Single-pen rule.** Every stroke occupies a half-open interval `[start, end)` in the ledger; no two intervals intersect. Edits (caret, delete, retype) and drags happen only while no stroke is drawing.

**Live edits.**
- *Label edit*: caret appears after the word and blinks at 2 Hz for 0.4 s; characters delete right-to-left at 0.12 s each; new characters are written by the pen in the accent colour. SFX: keyboard tick per deletion, marker squeak for the rewrite.
- *Drag*: arrow cursor moves to the object (0.4 s), marquee draws (0.3 s), handles appear, mouse down (click SFX), object follows the cursor on an arc with 20–40 px lift and lands with a 6 % overshoot spring; handles vanish 0.2 s after release.

**Captions.** One static grey handwritten line, bottom centre, changes only at sentence boundaries; never animated per word. Max 48 characters (16:9) / 30 per line, 2 lines (9:16).

**Camera.** Locked board. A scene ends on a clean white board (wipe: the eraser/hand pass or a 0.3 s cut to white) before the next drawing.

**SFX palette.** Marker squeak scaled to stroke length (−22 dB), short paper/board tap on pen down, keyboard ticks for edits, mouse click for selection, soft whoosh for drags, nothing on pen travel. Music: light ukulele/piano/pizzicato bed at −9 dB under voice, or none. Only use music the project has a licence for; record it in `audio/licences.md`.

## Variations

1. **White board** (default): above.
2. **Blackboard chalk**: board `#1F2A24`, chalk `#EEEDE6`, accent `#F2C14E`, caption `#B9B9B0`; line width +20 %, `jitterPts` amplitude 0.8 px, stroke alpha 0.9; chalk tap SFX instead of squeak.
3. **Blueprint**: board `#163A6B` with grid `rgba(255,255,255,.08)` every 40 px, ink `#EAF2FF`, accent `#FFD166`; lettering uppercase condensed (`sx: .85`).
4. **Notebook**: board `#FBF8EF`, rules `rgba(70,110,190,.18)` every 48 px, margin `#E06A6A`, pencil ink `#3A3A3A` at 3.2 px with 0.85 alpha; pencil scratch SFX.
5. **Two-marker colour**: white board, ink `#1E1E1E`, plus blue `#2F6FD6` for every "system" element and red `#D9453B` only for corrections.

## The template

`templates/scene.html`: 20 s sample "Work in short blocks". A desk and tired worker, a draining battery, the label `WORK 50 MIN` edited live to `25 MIN` in red, a happy break figure with a cup, a dashed slot, a real drag of the break figure into the slot, loop arrows and `REPEAT` underlined. 72 strokes, one pen. Read `references/stick-rig.md` for the shared rig and `references/pen-scheduler.md` for the queue, ledger and edit operations.

## Quality checklist

- [ ] `check_stroke_schedule.py` exits 0 for every scene; no group finishes after its cue.
- [ ] The pen is visible on every frame where a stroke grows; it never teleports (every stroke is preceded by a lift-and-travel).
- [ ] At least one live edit and one real drag per scene of 60 s or more.
- [ ] Stroke order is natural (heads before faces, outlines before details).
- [ ] One caption line, static per sentence, inside the safe area, not overlapping drawings.
- [ ] Scene ends on a clean board or a deliberate final composition.
- [ ] Both aspects checked at 4+ timestamps; no console errors; loudness −14 LUFS.

## Common mistakes

- Drawing at constant speed: use per-stroke ease-in-out and pauses between strokes.
- Writing whole sentences on the board: 1–3 words per label.
- Hiding the pen during edits: park it visibly so the viewer knows the "hand" has stepped back.
- Dragging by fading out and in. A drag must move continuously with the cursor.
- Music without a recorded licence.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Label not finished when the edit starts | Derive edit times from the label's last stroke end (the template computes `EDIT` from the ledger), or speed lettering 10–15 %. |
| Drawing lags the voice by seconds | Too much ink: cut detail (simpler props), lower point density, or move the cue earlier into the previous breath. |
| Checker reports overlap | Two `flush()` calls scheduled into the same window, or a manual `start` time. Always schedule through the queue. |
| Lines look robotic | Add seeded wobble (`jitterPts` 0.4–0.8 px) and vary speeds per group (figures faster, lettering slower). |
| Portrait drawings collide | Use the `G` layout table per aspect; stack groups vertically and enlarge 1.2×. |

## Works with

- `video-explainer`, `retention-scriptwriting`, `voiceover-direction`, `storyboard-shot-planning`.
- `walk-cycle-character-motion` when a drawn figure later walks; `character-design-consistency` for recurring characters.
- `deterministic-canvas-engine`, `sound-design-mix`, `video-assembly-render`, `video-quality-review`.
- Family: `stickman-minimal-style`, `stickman-talking-host-style`, `stickman-meme-shorts-style`, `stickman-survival-thriller-style`, `stickman-desktop-action-style`.

Example: `examples/habit-loop-plan.md`. Template data: `templates/stroke-cues.json`.
