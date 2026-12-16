---
name: cinematic-parallax-director
description: 3D Multi-Plane Parallax Camera & 2.5D Depth Engine for Satyanarayan Studio. Procedurally composites background, subject, and foreground visual layers into smooth, cinematic parallax camera moves (push-in, slow drift, float rise) directly to 1080p MP4 without After Effects or Blender.
license: MIT
---

# Cinematic Parallax Director

The 2.5D multi-plane camera and spatial depth engine for Satyanarayan Studio. Transforms flat 2D cutouts and backgrounds into depth-filled, cinematic documentary camera moves.

## 👑 Multi-Plane Speed Ratios

1. **Layer 1 (Background Canvas)**: 0.04x slow cinematic drift.
2. **Layer 2 (Hero Subject / Cutout)**: 0.12x dynamic zoom with gentle 25px float rise.
3. **Layer 3 (Foreground Vignette / Dust)**: Subtle vignette depth-of-field overlay.

## 🛠️ CLI Usage

```bash
# Render parallax push-in camera move
python3 ~/.gemini/config/skills/cinematic-parallax-director/scripts/parallax_camera.py --output /tmp/parallax.mp4 --duration 3.0
```
