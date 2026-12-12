---
name: multi-panel-collage-director
description: Vox 3-Way Dynamic Split-Screen Director for Satyanarayan Studio. Procedurally composites 3-panel dynamic layouts (Left: Evidence Card, Right-Top: Photo, Right-Bottom: Headline/Counter) directly to 1080p MP4.
version: 1.0.0
type: user_created_manual_skill
removable: true
author: Satyanarayan Studio
created_at: 2026-11-03T17:10:00+00:00
---

# Multi-Panel Collage Director // Vox 3-Way Dynamic Split-Screen Engine

> 📱 **Universal Operating Environment**: Termux Android & Desktop Linux/macOS/Windows.  
> 🪟 **Editorial Aesthetic**: Vox, Johnny Harris, Dhruv Rathee 3-way information-dense split screens.  
> 🛠️ **Architecture**: Pure Python PIL compositing + FFmpeg rawvideo piping.

---

## 🚀 CLI Usage & Commands

```bash
# Render a 3-way split collage video
python3 ~/.gemini/config/skills/multi-panel-collage-director/scripts/render_split_collage.py \
  --img1 /storage/emulated/0/Satyanarayan_Studio/<Project>/04_Assets/document.png \
  --img2 /storage/emulated/0/Satyanarayan_Studio/<Project>/04_Assets/photo.png \
  --headline "THE UNTOLD TRUTH" \
  --duration 2.5 \
  --output /storage/emulated/0/Satyanarayan_Studio/<Project>/04_Assets/split_collage.mp4
```
