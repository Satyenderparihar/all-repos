---
name: viral-clips-repurposer
description: Automated 16:9 Landscape to 9:16 Vertical Video Repurposing Engine for Satyanarayan Studio. Takes master widescreen documentary videos and extracts high-retention 30-60 second clips, converting them into 1080x1920 vertical format using professional Gaussian blurred wings or smart center cropping with full mobile safe zone clearance for YouTube Shorts and Instagram Reels.
license: MIT
---

# Viral Clips Repurposer

The automated multi-platform distribution engine for Satyanarayan Studio. Transforms 1 master 16:9 documentary into 3-5 viral 9:16 vertical clips without editing from scratch.

## 👑 Vertical Conversion Modes

1. **Blur Wings (`--mode blur_wings`) [Recommended for Documentaries]**:
   - The original 16:9 video sits sharp and centered in the 9:16 frame.
   - The top and bottom empty pillars are filled with a heavily blurred, scaled duplicate of the footage (`boxblur=25:5`).
   - Clean, professional aesthetic standard used by top creators (MKBHD, Vox, Vox Borders).
2. **Center Crop (`--mode center_crop`)**:
   - Zooms into the central 9:16 region of the 16:9 frame to fill the screen edge-to-edge.
   - Ideal for centered host dialogue or single-subject scenes.
3. **Mobile Safe Zones**:
   - Top 15% (160px) preserved for channel name & sound info.
   - Bottom 25% (350px) kept clear for TikTok / Reels caption marquee and action button rail.

## 🛠️ CLI Usage

```bash
# Extract 45s clip starting from 0.0s with blurred wings
python3 ~/.gemini/config/skills/viral-clips-repurposer/scripts/repurpose_clip.py \
  /storage/emulated/0/Satyanarayan_Studio/02_Placebo_Money/01_Video/Placebo_Money_Master_16x9.mp4 \
  /storage/emulated/0/Satyanarayan_Studio/02_Placebo_Money/01_Video/Placebo_Money_Short_01_9x16.mp4 \
  --start 0.0 \
  --duration 45.0 \
  --mode blur_wings

# Edge-to-edge center crop mode
python3 ~/.gemini/config/skills/viral-clips-repurposer/scripts/repurpose_clip.py master.mp4 reel.mp4 --start 15.0 --duration 30.0 --mode center_crop
```
