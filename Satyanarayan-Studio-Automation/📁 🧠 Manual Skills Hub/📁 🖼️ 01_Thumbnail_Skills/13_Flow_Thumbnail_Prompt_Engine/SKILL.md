---
name: flow-thumbnail-prompt-engine
description: Master Google Flow Thumbnail Prompt Generator for Satyanarayan Studio. Synthesizes creator consistency, 85mm prime optics, chiaroscuro rim lighting, high-contrast negative space safe zones, hero curiosity props, and color psychology into broadcast-grade Google Flow (Nano Banana 2.1 & Imagen 3) thumbnail prompts.
---

# Flow Thumbnail Prompt Engine: Master Google Flow AI Prompt Generator

> 🎨 **Authoritative System**: Synthesizes all 13 thumbnail skills into single, broadcast-grade Google Flow (`Banana Nano 2.1` / `Imagen 3`) photorealistic base prompts.
> 👑 **Rule 1.8 Compliance**: Enforces the Mandatory Google Flow Thumbnail Generation Law. Zero flat/dummy graphics.

---

## 📌 1. THE ALL-THUMBNAIL-SKILLS SYNTHESIS ARCHITECTURE

This engine brings together the core discoveries from all manual thumbnail skills into an integrated 2-step production workflow:

```mermaid
flowchart TD
    A["Topic & Script Locked"] --> B["flow-thumbnail-prompt-engine"]
    B --> C["Step 1: Google Flow Photorealistic Base Art (Banana Nano 2.1 / Imagen 3)"]
    C --> D["Step 2: viral-thumbnail-master (4K Typography, Box & Badge Overlay)"]
    D --> E["16:9 YouTube Master Thumbnail (3840x2160) & 9:16 Shorts/Reels Cover (1080x1920)"]
```

### The 7 Pillars Embedded in Every Prompt:
1. **Creator Character Sheet Consistency (`ai-character-consistency-studio`)**:
   - Anchors to the real creator portrait (`~/face_portrait.jpg`, `00_Host_and_Character_Sheets/`).
   - Retains authentic wire-rimmed aviator glasses, natural stubble, clean grooming, and dark charcoal crewneck with **ZERO AI facial distortion** (Rule 1.3).
2. **7 Signature Documentary Poses**:
   - `investigator`: Leaning in with piercing analytical curiosity, finger on chin.
   - `pointing`: Direct finger pointing at the hero prop or text safe zone.
   - `shocked`: Wide eyes, raised brows, hand near cheek in jaw-dropping revelation.
   - `financial_analyst`: Inspecting document or balance sheet with serious analytical focus.
   - `thinking`: Knuckle under chin, gazing thoughtfully upward at 45 degrees.
   - `warning`: Open palm facing camera in urgent 'STOP' gesture.
   - `tech_explainer`: Confident master gesture presenting the negative space.
3. **85mm f/1.4 Lens Optics & Chiaroscuro Lighting (`ai-camera-lens-optics-director`)**:
   - 85mm portrait prime lens at f/1.8 to f/2.0.
   - Shallow cinematic depth of field with buttery smooth background blur.
   - Chiaroscuro studio lighting with dramatic rim backlight separating subject contour from background.
4. **Dedicated 45% Negative Space (`youtube-ctr-neural-simulator`, `shot-composition`)**:
   - Strictly reserves 45-50% clean, dark textured charcoal wall on the left or right.
   - Zero chaotic gadgets, cluttered shelves, or extra furniture.
5. **Single Tangible Hero Curiosity Prop (`visual-metaphor-architect`)**:
   - One hyper-detailed physical object (e.g., ticking gold antique pocket watch, burning currency note, classified red wax seal dossier).
   - Grounded with crisp contact shadows.
6. **3 Psychological Color Variants (`ab-split-test-factory`, `viral-thumbnail-ab-variant-cloner`)**:
   - **Variant A (Amber / Golden Truth)**: Warm tungsten key light + golden amber rim light (Mindset, Habits, Wealth).
   - **Variant B (Cyan / High-Tech)**: Cool white key light + neon cyan rim light (AI, Tech, Science).
   - **Variant C (Crimson / Scam Noir)**: Low-key lighting + blood crimson rim light (Crime, Warning, Scams).
7. **Zero Fake AI Text Mandate**:
   - Prompts strictly forbid generating text, letters, or gibberish inside Google Flow.
   - Pure photorealistic base art is generated first; bold, static, zero-tofu typography is overlaid in Step 2 by `viral-thumbnail-master`.

---

## 🚀 2. CLI USAGE & EXECUTION

### Generate Flow Prompt & Thumbnail Spec:
```bash
python ~/.gemini/config/skills/flow-thumbnail-prompt-engine/scripts/generate_flow_thumbnail_prompt.py \
  --topic "The 72-Hour Rule" \
  --pose investigator \
  --color amber \
  --prop "an ornate vintage gold pocket watch with ticking Roman numerals" \
  --ratio 16:9 \
  --headline "72 HOURS" \
  --badge "जापानी सीक्रेट" \
  --out_dir "/storage/emulated/0/Satyanarayan_Studio/05_72_Hour_Rule_Japanese_Secret/02_Thumbnails"
```

### Outputs Generated:
1. `FLOW_THUMBNAIL_PROMPT.txt`: Ready-to-copy or auto-dispatch prompt for Google Flow.
2. `THUMBNAIL_SPEC.json`: Machine-readable metadata linking Flow generation with `thumbnail.py` overlay parameters.

---

## 🏷️ 3. STEP 2: MASTER TYPOGRAPHY OVERLAY

Once Google Flow renders the photorealistic base image, download/harvest it into `elements/raw/<base>.png` and run:

### 16:9 Master YouTube Thumbnail (3840x2160 4K):
```bash
python scripts/thumbnail.py \
  --base "elements/raw/<flow_image>.png" \
  --out "/storage/emulated/0/Satyanarayan_Studio/<Project>/02_Thumbnails/01_Master_YouTube_Thumbnail_16x9_4K.png" \
  --headline "72 HOURS" \
  --badge "जापानी सीक्रेट" \
  --style box
```

### 9:16 Shorts / Reels Cover (1080x1920):
```bash
python scripts/reel_cover.py \
  --base "elements/raw/<flow_image>.png" \
  --out "/storage/emulated/0/Satyanarayan_Studio/<Project>/02_Thumbnails/02_Master_Shorts_Reel_Cover_9x16_Upload.jpg" \
  --headline "72 HOURS" \
  --badge "जापानी सीक्रेट"
```
