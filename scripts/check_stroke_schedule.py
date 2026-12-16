#!/usr/bin/env python3
"""Check a whiteboard stroke ledger for single-pen discipline.

The ledger is what the scene exports as window.__scene.strokes:
  [{"id": "desk-0", "gid": "desk", "start": 0.20, "end": 0.48, "scene": 1}, ...]
or {"strokes": [...]}. Times are seconds; each stroke occupies [start, end).

Checks
  1. every stroke has start < end and finite numbers          (error)
  2. no two strokes overlap: one pen, one stroke at a time      (error)
  3. pen lift between strokes >= --min-lift seconds             (warning)
  4. optional --cues file: [{"gid": "label", "by": 7.9}]  -> group must finish by that time (error)
  5. optional --duration: no stroke may end after the scene     (error)

Exit codes: 0 clean, 1 schedule violation, 2 unreadable input.

Examples
  python3 check_stroke_schedule.py review/strokes.json
  python3 check_stroke_schedule.py review/strokes.json --min-lift 0.05 --duration 20 --cues storyboard/stroke-cues.json
  # dump the ledger from a scene with Playwright: page.evaluate("window.__scene.strokes")
"""
import argparse
import json
import math
import sys


def load(path):
    try:
        with open(path) as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        print(f"cannot read {path}: {e}", file=sys.stderr)
        sys.exit(2)
    if isinstance(data, dict):
        data = data.get("strokes", [])
    if not isinstance(data, list):
        print("ledger must be a list or {\"strokes\": [...]}", file=sys.stderr)
        sys.exit(2)
    return data


def main():
    ap = argparse.ArgumentParser(description="Single-pen stroke schedule checker (exit 0 ok, 1 violation, 2 bad input).")
    ap.add_argument("ledger", help="strokes JSON exported from window.__scene.strokes")
    ap.add_argument("--min-lift", type=float, default=0.03, help="warn when the pen lifts for less than this many seconds (default 0.03)")
    ap.add_argument("--duration", type=float, help="scene duration in seconds; strokes must end before it")
    ap.add_argument("--cues", help="JSON list of {gid, by}: the group must be fully drawn by time `by`")
    ap.add_argument("--quiet", action="store_true", help="print only problems and the verdict")
    a = ap.parse_args()

    strokes = load(a.ledger)
    errors, warns = [], []
    clean = []
    for i, s in enumerate(strokes):
        sid = str(s.get("id", f"#{i}"))
        try:
            st, en = float(s["start"]), float(s["end"])
        except (KeyError, TypeError, ValueError):
            errors.append(f"{sid}: missing or non-numeric start/end")
            continue
        if not (math.isfinite(st) and math.isfinite(en)) or en <= st:
            errors.append(f"{sid}: bad interval [{st}, {en})")
            continue
        clean.append((st, en, sid, str(s.get("gid", "")), s.get("scene", 1)))
    clean.sort()
    busy = 0.0
    for k, (st, en, sid, gid, sc) in enumerate(clean):
        busy += en - st
        if k:
            pst, pen, psid, _, psc = clean[k - 1]
            if st < pen - 1e-9:
                errors.append(f"overlap: {psid} [{pst:.3f},{pen:.3f}) and {sid} [{st:.3f},{en:.3f}) -> two pens at {st:.3f}s")
            elif st - pen < a.min_lift and psc == sc:
                warns.append(f"short lift {st - pen:.3f}s between {psid} and {sid}")
        if a.duration is not None and en > a.duration + 1e-9:
            errors.append(f"{sid} ends at {en:.3f}s after scene end {a.duration}s")
    if a.cues:
        cues = load(a.cues)
        for c in cues:
            ends = [en for st, en, sid, gid, sc in clean if gid == c.get("gid")]
            if not ends:
                errors.append(f"cue group '{c.get('gid')}' has no strokes")
            elif max(ends) > float(c["by"]) + 1e-9:
                errors.append(f"group '{c['gid']}' finishes at {max(ends):.3f}s, cue needs it by {c['by']}s")
    if not a.quiet and clean:
        span = clean[-1][1] - clean[0][0]
        groups = {}
        for st, en, sid, gid, sc in clean:
            g = groups.setdefault(gid or sid, [st, en, 0])
            g[0], g[1], g[2] = min(g[0], st), max(g[1], en), g[2] + 1
        print(f"{len(clean)} strokes, {len(groups)} groups, pen busy {busy:.2f}s of {span:.2f}s ({busy / span * 100:.0f}%)")
        for gid, (st, en, n) in sorted(groups.items(), key=lambda kv: kv[1][0]):
            print(f"  {gid:<14} {st:7.2f} -> {en:7.2f}  ({n} strokes)")
    for w in warns:
        print("warning:", w)
    for e in errors:
        print("ERROR:", e)
    print("FAIL" if errors else "OK: one pen, no overlapping strokes")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
