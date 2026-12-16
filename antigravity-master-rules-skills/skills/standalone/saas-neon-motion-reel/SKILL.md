---
name: saas-neon-motion-reel
description: Dark Purple Neon SaaS Motion-Graphics Reel Engine for AntiGem Mobile. Builds 1080x1920 30fps viral reels with spring-overshoot pop-ins, glowing UI cards, YouTube/screenshot framing, and Satyanarayan Verma Cartesia voiceover.
---

# 🎬 SaaS Neon Motion Reel Engine (`saas-neon-motion-reel`)

## 🎯 Purpose
Creates Apple / Framer / SaaS-grade **9:16 (1080x1920)** Dark Purple Neon Motion-Graphics Reels with:
- Deep midnight purple radial glow (`#080510` -> `#5F23B9`)
- Spring-overshoot pop-ins (`ease_out_back`), glowing progress bars, and pulsing neon CTAs
- Clean AntiGem PNG logo (`antigem_logo_clean.png`) & YouTube/app screenshot framing
- **Cartesia `sonic-3` Voiceover** (`Voice ID: d76254b8-178a-4a36-8ce1-3f932acbefb5`, expressive emotion/energy, `silenceremove` + fixed `atempo=1.18` + `loudnorm=I=-14`)

## 🚀 Usage
1. Place script or audio in `smooth_voice.wav` (or generate via `$CARTESIA_API_KEY` + `$CARTESIA_VOICE_ID`).
2. Run `python3 pro_reel_engine/build_unique_saas_reel.py` to render `1080x1920` `CRF 16` MP4.
