---
name: kinetic-portfolio-showcase-engine
description: Superfast 3D Kinetic Portfolio & Developer Resume Showcase Reel Engine for Satyanarayan Studio. Generates viral 9:16 vertical Instagram Reels and 16:9 YouTube/Web videos featuring 3D glassmorphic cards, live IDE code terminal typing, floating tech stack badges, and kinetic count-up metrics.
---

# 🚀 Kinetic Portfolio & Developer Showcase Reel Engine

## 1. Overview & Visual Aesthetic
Inspired by viral developer and designer animated showcase reels on Instagram and Twitter (like [Instagram Reel DegxvEKMFri](https://www.instagram.com/reel/DegxvEKMFri/)), this engine builds a **better, cleaner, and faster** programmatic portfolio video directly from code.

### 5 Architectural Visual Beats:
1. **Scene 1: Hero Identity & Hologram Status**:
   - Clean, dark radial obsidian background (`#0A0D14`).
   - Glowing status pill badge: `"AVAILABLE FOR ELITE ROLES 🟢"`.
   - Electric cyan title typography with glowing rule and floating tech stack badges.
2. **Scene 2: Sleek 3D IDE Code Terminal**:
   - macOS style rounded window buttons (Red, Yellow, Green).
   - Animated line-by-line typing code with real syntax highlighting.
   - Blinking cyan terminal cursor.
3. **Scene 3: 3D Floating Project Cards**:
   - Glassmorphic card styling (`rgba(20, 26, 42, 0.7)`), 3px glowing gradient borders.
   - Deep two-tier soft ambient shadows with specular rim lighting.
4. **Scene 4: Kinetic Metric Counters**:
   - 2x2 Cyber grid of giant animated numbers (`152+ Skills`, `100% Autopilot`, `14 Engines`, `4K Master`).
5. **Scene 5: High-Converting CTA Deck**:
   - Gold-bordered contact card with clickable links (GitHub, Portfolio, LinkedIn).

## 2. CLI Execution & Commands
```bash
# Render 9:16 Vertical Instagram Reel / YouTube Short (1080x1920)
python core/portfolio_engine.py --ratio 9:16 --out portfolio_reel_9x16.mp4

# Render 16:9 Landscape Video for YouTube / Website Hero (1920x1080)
python core/portfolio_engine.py --ratio 16:9 --out portfolio_web_16x9.mp4

# Integrated Studio CLI
python studio.py portfolio --ratio 9:16
```

## 3. Customizing Your Profile Data
Edit `core/portfolio_engine.py` or pass custom JSON:
- `name`: Your full name
- `role`: Target job title or specialty
- `tech_stack`: Array of core tools & frameworks
- `metrics`: Key achievements and quantifiable impact
- `contact`: GitHub, Portfolio, and Email
