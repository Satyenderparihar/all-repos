---
name: ai-video-toolkit
description: "End-to-end AI-native video production workflow integrating script structure, Cartesia neural voiceover, Google Flow image generation, cut-outs, edit choreography, Mix -14 LUFS, and FFmpeg MP4 render."
---

# AI Video Toolkit (`#38`)

Complete production pipeline turning a raw topic, article, or link into broadcast-grade 16:9 or 9:16 MP4 videos inside Satyanarayan Studio.

## When to Activate
- Producing complete AI-assisted videos from concept/script through voiceover, visuals, editing, audio mix, and final MP4 export.

## Full Production Sequence (Satyanarayan Studio `studio.py`)
1. **Narrative & Retention Architecture (`LINES.tsv`)**:
   - 3-Act arc: 0–20% paradox hook, ~65% signature visual climax beat, 80–100% payoff + seamless loop.
   - Write pure spoken prose in `LINES.tsv` (zero `[bracket]` tags).
2. **Neural Voiceover & Exact Word Timings (`VO.wav` + `WORDS.tsv`)**:
   - `python studio.py voice --voice anuj` (Cartesia TTS with per-line timing).
3. **Cinematic Visual Spec (`SHOTS.json` -> Google Flow `Nano Banana 2.1`)**:
   - Specify lens (`24mm`/`35mm`/`85mm`), lighting, palette, and explicit negative space for text.
   - Generate sequentially via `python studio.py generate` (`>=0.5s` pacing) and key props (`python studio.py key`).
4. **Motion Choreography & Variety QA (`EDIT.json`)**:
   - Enforce design variety (<=2 rubber stamps per video, organic drift zooms/springs, zero chaotic jitter).
   - Run mandatory QA: `python studio.py check` + `python studio.py sheet` (inspect `_stills/sheet.jpg`).
5. **Broadcast Audio Mix & Render (`master.mp4`)**:
   - `python studio.py mix` (-14 LUFS, voice ducking, SFX hits) -> `python studio.py preview` -> `python studio.py render`.
   - Combine with `remotion-skill` and `generative-media-skills` for custom React/motion overlays.
