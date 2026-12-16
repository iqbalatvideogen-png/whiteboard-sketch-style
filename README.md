# Whiteboard Sketch Animation

> Stroke-by-stroke pen drawing on white, live diagram edits, single-pen scheduling.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Stickman and character styles). Version 1.2.0.

Produces live-sketch whiteboard explainers where one visible pen draws every stroke in order on a clean white board: stick figures, props, hand-lettered labels, arrows and loops, plus believable on-screen edits (caret text edits, a marquee selection with handles, a real drag-and-drop). Enforces a single-pen schedule (no two strokes at once) through a stroke ledger and a checker script, keeps one grey handwritten caption line, and ships a runnable deterministic Canvas2D scene in 16:9 and 9:16 with pen cursor, pen lifts and travel, and variations (blackboard chalk, blueprint, notebook, marker colour). Use when the user asks for a "whiteboard animation", "whiteboard explainer", "drawing animation", "hand-drawn explainer where the pen draws", "VideoScribe-style video", "sketch-as-you-talk", "doodle video with a pen", or "live sketch explainer".

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/whiteboard-sketch-style.git ~/.claude/skills/whiteboard-sketch-style
```

Project-only install: clone into `<your-project>/.claude/skills/whiteboard-sketch-style` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `whiteboard-sketch-style` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the whiteboard-sketch-style skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  habit-loop-plan.md
references/
  pen-scheduler.md
  stick-rig.md
scripts/
  check_stroke_schedule.py
templates/
  scene.html
  stroke-cues.json
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Inspired by the publicly visible techniques of VideoScribe-style. This is an independent, original skill: it is not affiliated with or endorsed by them, and it contains none of their assets. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
