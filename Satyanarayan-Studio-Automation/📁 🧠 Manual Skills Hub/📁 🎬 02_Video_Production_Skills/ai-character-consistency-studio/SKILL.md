---
name: ai-character-consistency-studio
description: Master Consistent Host Face & Multi-Expression Prompt Engine for Satyanarayan Studio. Locks real creator identity across 7 signature documentary poses (Investigator, Pointing, Shocked, Financial Analyst, Thinking, Warning, Tech Explainer) for Google Flow (Nano Banana 2.1 & Imagen 3) with zero AI facial distortion and dedicated negative space for text and charts.
license: MIT
---

# AI Character Consistency Studio

The master character modeling and multi-pose consistency engine for Satyanarayan Studio. Ensures the host appears realistic, consistent, and naturally lit across all scenes without facial distortion or weird AI artifacts.

## 👑 Inviolable Face Preservation Laws

1. **Zero AI Facial Morphing**:
   - The host's original jawline, wire-frame glasses, dark crewneck/jacket, and authentic skin texture are strictly locked.
   - All prompts explicitly anchor to `00_Host_and_Character_Sheets/` reference images.
2. **Dedicated Negative Space Architecture**:
   - Every pose is deliberately framed off-center (Rule of Thirds) to provide clean, uncluttered negative space for kinetic headlines, charts, and evidence stickers.
3. **Cinematic Split Lighting**:
   - Eliminates flat AI cartoon looks by specifying directional lighting (rim light on shoulders, soft key light on glasses, dark charcoal documentary backdrop).

## 🛠️ CLI Usage

```bash
# Generate prompt for the Investigator pose
python3 ~/.gemini/config/skills/ai-character-consistency-studio/scripts/character_pose_builder.py --pose investigator --topic "Placebo Money"

# Generate prompt for the Pointing pose in 9:16 vertical
python3 ~/.gemini/config/skills/ai-character-consistency-studio/scripts/character_pose_builder.py --pose pointing --aspect 9:16

# View all 7 signature creator poses
python3 ~/.gemini/config/skills/ai-character-consistency-studio/scripts/character_pose_builder.py --all
```
