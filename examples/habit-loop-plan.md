# Worked example: "How a habit loop works" (90 s section plan)

Hypothetical section for a study-skills channel. The cue–routine–reward framing is a widely used teaching model; the script presents it as a model, and `research/ledger.md` records the source chosen in the research stage. No numbers are claimed.

## Script beats with drawing notes

```
[B01] Every habit starts with a cue.            -> draw: alarm clock (group "cue"), label CUE
[B02] Then comes the routine.                    -> draw: figure walking to a desk (group "routine"), label ROUTINE
[B03] And finally, a reward.                     -> draw: star + smiling face (group "reward"), label REWARD
[B04] Most people try to change the routine.     -> drag: marquee ROUTINE, shake it (two 8 px nudges), no change
[B05] It is easier to change the cue.            -> edit: CUE label -> "NEW CUE" (caret, retype in red)
[B06] Same reward, new trigger, new loop.        -> draw: three arrows closing the loop, word LOOP underlined
```

## Stroke plan and budget (16:9)

| Group | Cue word | Strokes | Ink (px) | Draw time |
|---|---|---|---|---|
| cue | "cue" 1.1 s | 9 | 1900 | 1.6 s |
| routine | "routine" 6.0 s | 14 | 2600 | 2.3 s |
| reward | "reward" 10.4 s | 10 | 1500 | 1.4 s |
| edit | "change the cue" 21.0 s | — | — | 1.6 s (pen parked) |
| loop | "new loop" 27.2 s | 3 + 8 letters | 2100 | 2.0 s |

Pen busy ≈ 9 s in a 32 s stretch (28 %), leaving room for holds.

## stroke-cues.json

```json
[{"gid": "cue", "by": 5.5}, {"gid": "routine", "by": 10.0}, {"gid": "reward", "by": 14.0}, {"gid": "loop", "by": 31.0}]
```

## Checks run

1. `check_stroke_schedule.py review/strokes.json --cues storyboard/stroke-cues.json --duration 32` → OK.
2. Screenshots at 1.5, 6.5, 12, 18, 21.6, 30 s in both aspects; captions inside the safe area; drag visibly continuous at 21.0–22.2 s (frame-by-frame scrub).
3. SFX list exported from `__scene.events`: squeak per long stroke, two key ticks, one click, one whoosh.

## What changed after review

- The walking figure in B02 slid on the board: switched to `gait()` with phase from distance (see `walk-cycle-character-motion`).
- "ROUTINE" label finished after the narration moved on: lettering speed raised from 820 to 950 px/s for that group only.
