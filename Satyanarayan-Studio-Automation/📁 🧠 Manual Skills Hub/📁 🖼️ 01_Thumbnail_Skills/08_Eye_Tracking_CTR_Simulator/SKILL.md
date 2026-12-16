---
name: youtube-ctr-neural-simulator
description: Computer Vision Eye-Tracking & Mobile Feed Contrast/Saliency Heatmap Simulator for Satyanarayan Studio. Simulates YouTube mobile dark-mode feeds with competitor thumbnails, computes spectral/luminance visual saliency heatmaps, and tests 0.3-second glance attention capture with Feed Dominance scoring.
version: 1.0.0
type: user_created_manual_skill
removable: true
author: Satyanarayan Studio
created_at: 2026-11-03T16:20:00+00:00
---

# YouTube CTR Neural Simulator // Computer Vision Eye-Tracking & Feed Dominance Engine

> 📱 **Universal Operating Environment**: Termux Android & Desktop Linux/macOS/Windows.  
> 🎯 **Core Mandate**: Eliminate guesswork in thumbnail design by predicting exact human gaze trajectories (0.1s glance, 0.3s fixation, 0.5s focus) and simulating real YouTube mobile dark-mode app feeds alongside competitors.

---

## ⚡ 1. What This Skill Does

When a thumbnail is created, viewers in the YouTube mobile app only take **0.3 seconds** to decide whether to click or scroll away. The `youtube-ctr-neural-simulator` evaluates this through:

1. **Biological Saliency Heatmap (`_attention_heatmap.png`)**:
   - Uses a multi-scale luminance variance, color opponency (R-G, B-Y), and biological center-prior gaze model (Itti-Koch & Spectral Residual).
   - Generates a Turbo/Jet color gradient overlay (Blue $\to$ Cyan $\to$ Green $\to$ Yellow $\to$ Red) showing exact eye-fixation hot zones.
   - Automatically marks the Top 3 fixation trajectory points:
     - **#1 Peak**: 0.1s Initial Glance (Hero Face / Focal Prop)
     - **#2 Peak**: 0.3s Secondary Fixation (Bold Headline / Highlight Box)
     - **#3 Peak**: 0.5s Context Confirmation (High-Stakes Clue)

2. **1080x2280 YouTube Mobile Dark-Mode Feed Simulation (`_feed_simulation.jpg`)**:
   - Embeds candidate thumbnail into a pixel-accurate YouTube mobile app feed (#0F0F0F dark mode).
   - Renders Android status bar, YouTube search header, channel avatar, bold multi-line title, and duration badge ("04:32").
   - Compares candidate directly against a synthetic high-contrast competitor thumbnail to evaluate visual contrast, border separation, and feed pop.

3. **Feed Dominance & CTR Scoring (0-100%)**:
   - **Focal Ratio**: Hero-to-background contrast multiplier ($>2.5\times$ required for viral grade).
   - **Border Separation**: Ensures thumbnail doesn't dissolve into YouTube's #0F0F0F dark background.
   - **Clutter Penalty**: Flags competing visual noise that delays glance decision.

---

## 🚀 2. CLI Usage & Commands

```bash
# Basic run on any thumbnail
python3 ~/.gemini/config/skills/youtube-ctr-neural-simulator/scripts/simulate_feed.py \
  --thumbnail /path/to/thumbnail.jpg \
  --title "₹500 का जाली नोट और दिमाग का खेल: The Placebo Trap" \
  --channel "Satyanarayan Studio"

# Specify custom output directory
python3 ~/.gemini/config/skills/youtube-ctr-neural-simulator/scripts/simulate_feed.py \
  --thumbnail /path/to/thumbnail.jpg \
  --output_dir /path/to/output_folder

# Output clean JSON for automated pipelines
python3 ~/.gemini/config/skills/youtube-ctr-neural-simulator/scripts/simulate_feed.py \
  --thumbnail /path/to/thumbnail.jpg \
  --json
```

---

## 📊 3. Saliency Benchmark Standards

| Grade | Score | Interpretation | Directorial Action |
| :--- | :--- | :--- | :--- |
| **A+** | 88 - 100% | **VIRAL DOMINANT** | Ready to publish. Immediate 0.1s gaze capture, zero clutter. |
| **A** | 78 - 87% | **HIGH RETENTION** | Strong CTR potential. Great contrast, clean hierarchy. |
| **B** | 65 - 77% | **MODERATE CTR** | Acceptable, but background may be slightly noisy or text border low-contrast. |
| **C** | < 65% | **NEEDS REWORK** | Eye gets lost. Subject blends into dark feed or has $>3$ scattered focal points. |

---

## 🛠️ 4. Rules & Architecture Compliance

- **Pure Python & Zero Extra Packages**: Relies exclusively on standard library, `PIL`, and `numpy`.
- **Persistent Archiving (Rule 1.5)**: Master script mirrored at `~/.gemini/config/manual_skills_archive/youtube-ctr-neural-simulator/`.
- **Output Storage**: Generates both high-res heatmap (`.png`) and feed mockups (`.jpg`) inside the project's `02_Thumbnails/` folder without contaminating other directories.
