# Long Legs (example)
"In this town, the more you doomscroll, the longer your legs get." 140 word-by-word shots, 94 s.
- `story.json` — the finished storyboard (timing comes from the voice-over; run `bs.py estimate` to preview without one)
- `script.txt` — the narration
- `build_shots.py` — how the 140 shots were authored: one visual per word group, phones inside their scenes, fixed-point cameras for growth. It reads `build/timing.json` (from `bs.py align`) for the line texts.
- `sfx_plan.py` — story-specific sound beats added on top of the automatic sounds
