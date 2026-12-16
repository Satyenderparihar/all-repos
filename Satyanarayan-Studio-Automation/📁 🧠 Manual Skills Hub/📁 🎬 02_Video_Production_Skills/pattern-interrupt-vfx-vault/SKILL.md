---
name: pattern-interrupt-vfx-vault
description: Vox & Dhruv Rathee Style Procedural Pattern Interrupt VFX Vault for Satyanarayan Studio. Procedurally renders 1080p MP4 visual shockwaves (anamorphic letterbox snaps, CRT TV turn-off collapses, RGB chromatic aberration glitches, red string conspiracy pins).
version: 1.0.0
type: user_created_manual_skill
removable: true
author: Satyanarayan Studio
created_at: 2026-11-03T16:35:00+00:00
---

# Pattern Interrupt VFX Vault // Procedural Visual Shockwave & Retention Engine

> 📱 **Universal Operating Environment**: Termux Android & Desktop Linux/macOS/Windows.  
> 🎬 **Aesthetic Heritage**: Vox, Johnny Harris, Dhruv Rathee, Netflix true-crime visual interruptions.  
> 🛠️ **Architecture**: 100% procedural Python rendering via Pillow, NumPy, and FFmpeg rawvideo piping.

---

## ⚡ 1. What This Skill Does

Viewers inevitably experience attention drift around the 20-second mark. The `pattern-interrupt-vfx-vault` renders crisp 1080p MP4 overlay animations to break habituation:

1. **`letterbox_snap`**: Cinematic 2.39:1 widescreen black bars slam down over 0.25s with elastic spring overshoot, shifting tone into intense dramatic seriousness.
2. **`crt_off`**: Vintage CRT TV screen collapse (compresses vertically into a bright horizontal phosphorescent slit, collapses to a single point, then disappears to black).
3. **`rgb_glitch`**: Digital chromatic aberration split (Red channel left, Cyan right) with horizontal scanline tears. Used when exposing a scam, lie, or system glitch.
4. **`red_string`**: Dynamic red yarn conspiracy connector snapping between two forensic pins on a cork board.

---

## 🚀 2. CLI Usage & Commands

```bash
# Render a 1.0s anamorphic letterbox snap
python3 ~/.gemini/config/skills/pattern-interrupt-vfx-vault/scripts/render_vfx.py \
  --preset letterbox_snap \
  --duration 1.0 \
  --output /storage/emulated/0/Satyanarayan_Studio/<Project>/04_Assets/letterbox_snap.mp4

# Render an RGB glitch hit for a fraud reveal
python3 ~/.gemini/config/skills/pattern-interrupt-vfx-vault/scripts/render_vfx.py \
  --preset rgb_glitch \
  --duration 0.8 \
  --output /storage/emulated/0/Satyanarayan_Studio/<Project>/04_Assets/glitch_hit.mp4

# Render a CRT TV turn-off
python3 ~/.gemini/config/skills/pattern-interrupt-vfx-vault/scripts/render_vfx.py \
  --preset crt_off \
  --duration 0.8 \
  --output /storage/emulated/0/Satyanarayan_Studio/<Project>/04_Assets/crt_off.mp4
```
