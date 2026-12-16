---
name: kinetic-dataviz-artist
description: Vox & Dhruv Rathee Style Kinetic Data-Viz, Animated Compounding Curves & Counter Engine for Satyanarayan Studio. Procedurally renders high-contrast animated exponential curves, live financial count-ups, and progress bars directly to 1080p MP4 using Pillow and FFmpeg without heavy graphical dependencies.
license: MIT
---

# Kinetic Data-Viz Artist

The master procedural motion graphics and data-visualization engine for Satyanarayan Studio. Transforms dry statistics, financial figures, and compounding concepts into cinematic, high-retention visual animations.

## 👑 Visual Motion Archetypes

1. **Exponential Compounding Curve (`--type curve`)**:
   - Progressive animated line graph with grid coordinates.
   - Glowing leading tracer dot on the curve peak.
   - Ideal for James Clear 1% Rule, stock market trends, inflation surges, and viral growth curves.
2. **Live Financial Counter (`--type counter`)**:
   - Smooth cubic ease-out counting from `start` to `end` with currency formatting (e.g., `₹0` to `₹5,00,000`).
   - High-contrast electric gold digits with soft drop shadow and bottom progress meter.
   - Ideal for scam exposure, wealth accumulation, and shocking statistical losses.

## 🛠️ CLI Usage

```bash
# Render 1% Compounding Curve chart
python3 ~/.gemini/config/skills/kinetic-dataviz-artist/scripts/render_chart.py --type curve --title "THE 1% COMPOUNDING RULE" --output /tmp/compounding.mp4

# Render Financial Loss Counter
python3 ~/.gemini/config/skills/kinetic-dataviz-artist/scripts/render_chart.py --type counter --start 0 --end 500000 --prefix "₹" --label "TOTAL MONEY SCAMMED" --output /tmp/counter.mp4
```
