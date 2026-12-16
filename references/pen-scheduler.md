# Pen scheduler, stroke ledger and live edits

## Data model

```js
QUEUE.push({ gid, pts, cue, speed, w, col, dash, min })
```

- `gid`: semantic group (`desk`, `worker`, `label`). Groups are what the narration refers to and what the checker reports.
- `pts`: polyline in canvas pixels, densified (`dense(pts, 6)`) so partial drawing is smooth.
- `cue`: earliest start time (seconds) — usually the anchor word onset minus 0.1 s. Only the first stroke of a group needs a cue; the rest follow.
- `speed`: px/s. Defaults: lines 1600, figures 1500, lettering 820, small details 300–500. Multiplied by `SPF` (1.25 in 16:9, 1.45 in 9:16) because drawings are larger.
- `min`: minimum stroke time (0.06 s letters, 0.1 s lines) so tiny strokes are still visible.

## Scheduling: `flush()`

For each unscheduled stroke in order:

```
travel = distance(previous stroke end, this stroke start)
lift   = previous ? 0.04 + min(0.30, travel / 4200) : 0
start  = max(penT + lift, cue)
dur    = max(min, length / speed)
end    = start + dur ;  penT = end
```

Call `flush()` whenever later timing depends on when drawing finishes (for example, an edit must start after the label is written: `const tLabel = flush(); const e0 = Math.max(4.6, tLabel + .2);`). This keeps the whole schedule derived from one pen rather than hand-typed times, which is what prevents overlaps.

## Drawing a frame

For every stroke: if `t >= end` draw it whole; if `start <= t < end` draw `partial(pts, ease_pen((t - start) / dur))` and remember the tip; otherwise skip. Pen position:

1. a stroke is growing → pen at the tip, down;
2. between strokes → interpolate from the previous end to the next start over the lift window, raised;
3. edit or drag window → pen parked at the board edge (bottom right), raised;
4. after the last stroke → parked.

## Ledger and checking

```js
const LEDGER = QUEUE.map((q, i) => ({ scene: 1, id: q.gid + '-' + i, gid: q.gid, start: +q.start.toFixed(3), end: +q.end.toFixed(3) }));
boot({ ..., extra: { strokes: LEDGER } });
```

Dump: `page.evaluate("window.__scene.strokes")` with Playwright, save as `review/strokes.json`, then:

```
python3 scripts/check_stroke_schedule.py review/strokes.json --duration 20 --cues storyboard/stroke-cues.json
```

`stroke-cues.json` lists groups that must be finished by a time (`[{"gid": "label", "by": 8.2}]`), typically the word where the narration moves on. Exit 0 = clean, 1 = overlap / late group / stroke past the end, 2 = unreadable file.

## Live label edit (template `EDIT`)

| Phase | Time | Picture | SFX |
|---|---|---|---|
| caretIn | e0 | text caret appears after the old value, blinking 2 Hz | none |
| del0 | e0 + 0.45 | last character removed | key tick |
| del5 | e0 + 0.75 | next character removed | key tick |
| caretOut | e0 + 1.25 | caret disappears | none |
| rewrite | ≥ caretOut + 0.1 | pen writes the new value in red through the queue | marker squeak |

Leave the replaced space empty (do not shift the rest of the label) — the template reserves the width of the longer value via `textWidth`.

## Real drag (template `DRAG`)

| Phase | Offset from d0 | Picture |
|---|---|---|
| acquire | 0 | arrow cursor glides to the object's corner |
| grab | +0.35 | marquee drawn, 8 handles, mouse-down click |
| move0 → move1 | +0.5 → +1.6 | group offset follows `E.io` with an arc lift of 40 px; cursor and handles move with it |
| release | +1.9 | overshoot settle (damped 6 px), mouse-up |
| gone | +2.15 | handles and cursor fade; pen can resume |

The moved group keeps its strokes; only a translation is applied, so the ledger stays valid.

## Speed budget per scene

A 20 s scene comfortably holds 60–80 strokes (pen busy ~45 %). Above ~60 % busy the drawing feels rushed and edits get squeezed; split the scene or simplify drawings.
