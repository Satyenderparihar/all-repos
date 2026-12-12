---
name: neuro-caption-crafter
description: Alex Hormozi & MrBeast Style Dynamic Active-Word Kinetic Subtitle Crafter for Satyanarayan Studio. Generates broadcast-grade .ass & .srt subtitle files featuring word-by-word electric gold active highlights, contextual emoji injection, and strict mobile safe zone clearance for 9:16 Shorts and Reels.
license: MIT
---

# Neuro-Caption Crafter

The high-retention subtitle and kinetic caption engine for Satyanarayan Studio. Eliminates boring static subtitles by turning words into rhythmic visual animation.

## 👑 Subtitle Pacing Laws

1. **Word-by-Word Active Highlighting**:
   - The spoken word pops in electric gold (`&H003FD2FF`) with a subtle 8% scale bounce.
   - Non-active words remain crisp white with heavy black stroke to ensure 100% legibility on bright backgrounds.
2. **Contextual Micro-Emojis**:
   - Automatically pairs psychological punch words with emojis (e.g., 💸 for money, 🧠 for brain, ⚠️ for risk).
3. **Mobile Safe Zone Protection**:
   - Subtitles are positioned at `MarginV = 320px`, ensuring they never clash with TikTok, Reels, or Shorts caption marquees or UI buttons.

## 🛠️ CLI Usage

```bash
# Generate kinetic .ass subtitles from project's LINES.tsv
python3 ~/.gemini/config/skills/neuro-caption-crafter/scripts/neuro_captions.py --lines LINES.tsv --output captions.ass

# Burn subtitles directly into video with FFmpeg
ffmpeg -i input.mp4 -vf "ass=captions.ass" -c:a copy output_subtitled.mp4
```
