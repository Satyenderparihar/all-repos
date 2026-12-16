# 🎨 Satyanarayan Studio // Style Reference Assets

> 🖼️ **Visual Ground-Truth Benchmark Libraries**: Curated high-resolution reference frames and composition archetypes used to calibrate and audit Google Flow prompt generations and OpenCV rendering styles.

---

## 🗂️ Reference Collections

### 1. 🎬 [Vox Style Reference](🎬%20Vox%20Style%20Reference/) (46 Frames)
- **Aesthetic**: Tactile waxy paper collage, archival document textures, red string conspiracy links, analog clock sweeps, and forensic evidence callouts.
- **Reference Sources**: Vox Borders, Johnny Harris, Dhruv Rathee, and Magnates Media.
- **Usage**: Used by `styles/vox_documentary.py` to calibrate paper grain overlay, numeral collages, and desk flat-lays.

---

### 2. ✏️ [Stickman Style Reference](✏️%20Stickman%20Style%20Reference/) (21 Frames)
- **Aesthetic**: Warm `#F8F6EF` fine paper canvas, thick black ink stickmen, signature 3-color accents (Sunflower Yellow, Cobalt Blue, Tomato Red), hand-drawn arrows, and circled notes.
- **Reference Sources**: Kaomei stickman explainer animations, MinutePhysics, and modern sketchbook shorts.
- **Usage**: Used by `styles/stickman_hybrid.py` to ensure bold, expressive character poses and zero AI plastic looks.

---

### 3. 🏷️ [Sticker Style Reference](🏷️%20Sticker%20Style%20Reference/) (16 Frames)
- **Aesthetic**: Die-cut vinyl stickers with crisp white contour outlines (`rgba(255, 255, 255, 0.95)`), two-tier soft drop shadows, and vibrant pop-in sticker layouts over dark or paper backdrops.
- **Usage**: Calibrates `core/key.py` adaptive contour stroke thickness and padding standards.

---

## 🔍 How to Use Reference Frames in Production

When authoring prompts in `SHOTS.json` or prompting Google Flow:
1. Browse the corresponding style reference folder.
2. Observe framing, lighting contrast, and empty negative space safe zones.
3. Align your shot prompt's `lighting`, `palette`, and `composition` with these benchmark frames to maintain studio-grade visual consistency.

