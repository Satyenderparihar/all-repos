---
name: infinite-shorts-generator
description: 1-Click Multi-Angle Infinite 9:16 Shorts/Reels Batch Engine for Satyanarayan Studio. Automatically decomposes any long-form video topic, article, or master explainer into 5 distinct viral 9:16 short-form scripts with different psychological hooks and complete production manifests (LINES.tsv, SHOTS.json, EDIT.json) conforming to Rule 1.6 isolation.
version: 1.0.0
type: user_created_manual_skill
removable: true
author: Satyanarayan Studio
created_at: 2026-11-03T16:20:00+00:00
---

# Infinite Shorts Generator // 1-Click Multi-Angle 9:16 Viral Batch Engine

> 📱 **Universal Operating Environment**: Termux Android & Desktop Linux/macOS/Windows.  
> 🎬 **Content Strategy**: 1 Idea $\to$ 5 Viral Shorts (Multi-Angle Audience Diversification).  
> 📁 **Architectural Rule**: Strict 100% adherence to Rule 1.6 ("1 Video = 1 Master Folder" Architecture).

---

## ⚡ 1. The 5 Viral Angle Archetypes

Every topic can be presented in multiple distinct psychological framings to capture different viewer mindsets:

1. **Angle 1: The Paradox Hook (`Short_01_Paradox_Hook`)**:
   - Challenges widespread intuitive belief (*"₹500 का नोट असल में ₹0 का है..."*).
   - High cognitive dissonance $\to$ sparks intense comment debates.

2. **Angle 2: The Actionable 30s Hack (`Short_02_Actionable_Rule`)**:
   - Practical tactical advice (*"अगली बार जब दिमाग में डर आए, तो बस यह 30 सेकंड का नियम याद रखना..."*).
   - Maximizes Save & Share algorithmic signals.

3. **Angle 3: The Dark Origin / Conspiracy (`Short_03_Dark_Origin`)**:
   - Historical origin story (*"साल 1971 में एक ऐसा फैसला हुआ जिसने दुनिया की व्यवस्था बदल दी..."*).
   - Noir style, chiaroscuro lighting, deep curiosity.

4. **Angle 4: The Subconscious Trap (`Short_04_Mind_Trap`)**:
   - Direct personal confrontation (*"क्या आप जानते हैं कि आपका दिमाग हर रोज़ आपको धोखा दे रहा है?"*).
   - Exposes dopamine loops and psychological bias.

5. **Angle 5: The 'What If' Infinite Loop (`Short_05_What_If_Loop`)**:
   - High-stakes hypothetical simulation (*"सोचिए अगर कल सुबह अचानक..."*).
   - Seamless loop back into the first sentence for $>100\%$ average percentage viewed.

---

## 🚀 2. CLI Usage & Commands

```bash
# Generate 5 complete Shorts projects from any topic
python3 ~/.gemini/config/skills/infinite-shorts-generator/scripts/batch_shorts.py \
  --topic "The Placebo Effect" \
  --output_dir /storage/emulated/0/Satyanarayan_Studio/Batch_Shorts

# Run for a specific financial or mindset topic
python3 ~/.gemini/config/skills/infinite-shorts-generator/scripts/batch_shorts.py \
  --topic "Compound Interest"
```

---

## 📁 3. Generated Project Architecture (Strict Rule 1.6)

Each of the 5 generated Shorts projects is self-contained with zero common dumping grounds:

```
📁 Batch_<Topic>/
├── 📁 Short_01_Paradox_Hook/
│   ├── 📁 01_Video/
│   ├── 📁 02_Thumbnails/
│   ├── 📁 03_Audio/
│   ├── 📁 04_Assets/
│   └── 📁 05_Script_and_Project_Files/
│       ├── LINES.tsv       (Calibrated 35-42s spoken prose with pauses)
│       ├── SHOTS.json      (Google Flow 9:16 prompts & camera directions)
│       ├── EDIT.json       (9:16 mobile safe zone layout)
│       └── METADATA.json   (Title, hook framework, viral tags)
├── 📁 Short_02_Actionable_Rule/ ...
├── 📁 Short_03_Dark_Origin/ ...
├── 📁 Short_04_Mind_Trap/ ...
└── 📁 Short_05_What_If_Loop/ ...
```
