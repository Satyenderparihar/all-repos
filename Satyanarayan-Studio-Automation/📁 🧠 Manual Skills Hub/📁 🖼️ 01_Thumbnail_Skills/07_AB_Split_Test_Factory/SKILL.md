---
name: ab-split-test-factory
description: Automated 3-Way A/B/C Video Hook & Thumbnail Variant Factory for YouTube Studio Test & Compare. Generates 3 distinct psychological thumbnail variants (Emotion Focus, Prop Focus, Bold Box Minimalist) and 3 video hook variations.
version: 1.0.0
type: user_created_manual_skill
removable: true
author: Satyanarayan Studio
created_at: 2026-11-03T16:35:00+00:00
---

# A/B Split Test Factory // YouTube Studio 3-Way Test & Compare Engine

> 📱 **Universal Operating Environment**: Termux Android & Desktop Linux/macOS/Windows.  
> 🎯 **Core Strategy**: YouTube Studio native 3-way split testing ("Test & Compare") to guarantee maximum organic CTR.  
> 🧠 **Psychological Cohort Testing**: Variant A (Emotion/Face), Variant B (Curiosity Prop), Variant C (High-Contrast Bold Box).

---

## ⚡ 1. The 3 Winning Thumbnail Archetypes

1. **Variant A: Emotion & Face Focus (`Thumbnail_Variant_A_Emotion.jpg`)**:
   - High expressive intensity with dramatic edge rim lighting.
   - Captures impulse clicks in the YouTube Mobile Home Browse feed.
2. **Variant B: High-Stakes Mystery Prop (`Thumbnail_Variant_B_Prop.jpg`)**:
   - Focuses attention on the focal object (e.g. burning banknote, classified cassette tape) with a bold warning callout.
   - Siphons traffic from "Up Next" Suggested video rails.
3. **Variant C: High-Contrast Box Typography (`Thumbnail_Variant_C_BoxMinimalist.jpg`)**:
   - 3-word punchy headline inside vibrant highlight boxes (Yellow on Black + White on Crimson).
   - Instant 0.1s legibility on small phone screens in dark mode.

---

## 🚀 2. CLI Usage & Commands

```bash
# Generate 3-way split test package for any project
python3 ~/.gemini/config/skills/ab-split-test-factory/scripts/generate_split_tests.py \
  --image /storage/emulated/0/Satyanarayan_Studio/<Project>/02_Thumbnails/base_master.jpg \
  --topic "Placebo Money" \
  --output_dir /storage/emulated/0/Satyanarayan_Studio/<Project>/02_Thumbnails/AB_Test_Package
```
