---
name: forensic-evidence-animator
description: Johnny Harris & Vox Style Forensic Evidence, Redaction & Classified Document Animator for Satyanarayan Studio. Procedurally renders sliding black censor bar reveals, distress rubber stamps (CONFIDENTIAL/CLASSIFIED), and yellow highlighter wipes directly to 1080p MP4.
license: MIT
---

# Forensic Evidence Animator

The investigative documentary visual effects engine for Satyanarayan Studio. Adds cinematic authenticity to financial exposés, crime procedurals, and conspiracy breakdowns.

## 👑 Forensic Visual Archetypes

1. **Sliding Redacted Censor Bar (`--mode redact`)**:
   - Vintage textured paper background with typed monospace or sans text.
   - Solid black censor bar (`████████`) that slides or wipes off to dramatically expose the secret word/phrase.
2. **Distressed Rubber Stamp Slam (`--mode stamp`)**:
   - Double-bordered rectangular ink stamp (`CLASSIFIED`, `SCAM DETECTED`, `CONFIDENTIAL`).
   - Lands with an authentic elastic overshoot settle bounce (1.35x -> 1.0x) synchronized to tactile audio hits.

## 🛠️ CLI Usage

```bash
# Render sliding censor bar reveal
python3 ~/.gemini/config/skills/forensic-evidence-animator/scripts/render_forensic.py --mode redact --text "BANK SCAM EXPOSED" --output /tmp/redact.mp4

# Render distressed red rubber stamp slam
python3 ~/.gemini/config/skills/forensic-evidence-animator/scripts/render_forensic.py --mode stamp --text "CONFIDENTIAL" --color red --output /tmp/stamp.mp4
```
