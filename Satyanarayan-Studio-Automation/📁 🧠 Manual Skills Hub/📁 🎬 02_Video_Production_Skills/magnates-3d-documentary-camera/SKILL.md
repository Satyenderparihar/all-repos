---
name: magnates-3d-documentary-camera
description: Magnates Media & Lemmino 2.5D Isometric 3D Space, tilt-shift lens blur, floating evidence cards in 3D perspective, and camera orbits over tabletop surfaces using pure Python (Pillow, NumPy) and FFmpeg.
version: 1.0.0
type: user_created_manual_skill
removable: true
author: Satyanarayan Studio
created_at: 2026-11-03T16:35:00+00:00
---

# Magnates 3D Documentary Camera // 2.5D Isometric 3D Depth Engine

> 📱 **Universal Operating Environment**: Termux Android & Desktop Linux/macOS/Windows.  
> 🎬 **Directorial Aesthetic**: Magnates Media, Lemmino, Vox forensic tabletops, Netflix true-crime documentarian camera sweeps.  
> 🛠️ **Architecture**: 100% pure Python projective transform matrices + 2-tier contact/ambient soft shadows + depth-of-field tilt-shift + FFmpeg piping. Zero Blender/After Effects overhead.

---

## ⚡ 1. What This Skill Does

Flat, static 2D images often look like PowerPoint slides. The `magnates-3d-documentary-camera` transforms photos, banknotes, documents, and newspaper clippings into cinematic 2.5D physical cards floating in a rich 3D tabletop environment:

1. **3D Projective Geometry**:
   - Calculates 8-coefficient homography matrices to yaw ($-14^\circ \to +14^\circ$), pitch ($24^\circ$ tilt-down), and zoom into cards dynamically.
2. **Two-Tier Photorealistic Shadow Compositing**:
   - Padded tight contact shadow (16px blur) + deep soft ambient diffuse shadow (54px blur) underneath the floating card.
3. **Cinematic Tilt-Shift Lens Blur**:
   - Replicates high-end macro cinema lenses ($f/1.8$) by keeping the primary focal plane razor sharp while smoothly blurring foreground and background.
4. **Camera Trajectory Modes**:
   - `--camera orbit`: Sweeping dynamic arc around the evidence card.
   - `--camera flythrough`: Slow dramatic push-in down into the core detail.
   - `--camera tilt_shift_drift`: Horizontal cinematic macro tracking shot.

---

## 🚀 2. CLI Usage & Commands

```bash
# Render a 3.0s orbit around an evidence card or banknote
python3 ~/.gemini/config/skills/magnates-3d-documentary-camera/scripts/render_3d_camera.py \
  --image /storage/emulated/0/Satyanarayan_Studio/<Project>/04_Assets/evidence_card.png \
  --output /storage/emulated/0/Satyanarayan_Studio/<Project>/01_Video/3d_evidence_sweep.mp4 \
  --duration 3.0 \
  --camera orbit

# Render a dramatic macro flythrough
python3 ~/.gemini/config/skills/magnates-3d-documentary-camera/scripts/render_3d_camera.py \
  --image /path/to/dossier.png \
  --output /path/to/flythrough.mp4 \
  --duration 2.5 \
  --camera flythrough
```
