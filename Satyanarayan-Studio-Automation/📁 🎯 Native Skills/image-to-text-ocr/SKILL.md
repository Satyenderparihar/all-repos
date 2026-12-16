---
name: image-to-text-ocr
description: Superfast multi-core offline batch Image-to-Text (OCR) engine for extracting text, prompts, tables, and multi-column infographics from 1 image or 100,000+ (lakhs of) images in one click via `studio.py ocr`.
---

# Image-to-Text (OCR) — Satyanarayan Superfast Batch Engine

> Native ARM64/Desktop C++ Tesseract 5.5 + In-Memory PGM Streaming + Bounded-Memory Multi-Core Python Pipeline (`img_to_text.py`).

## When to Use This Skill
- Whenever the user sends 1 image, multiple carousel screenshots, WhatsApp/Telegram images, or a folder with **thousands/lakhs of images** and wants text extracted fast.
- Whenever converting infographic prompt cards (`/shortcut` grids), PDF page renders, or screenshots into clean Markdown, JSONL, JSON, or plain text.

## 1-Click Commands (`studio.py ocr`)

```bash
# Single image to terminal
python studio.py ocr path/to/image.jpg

# Prompt/shortcut carousel cards -> structured Markdown table
python studio.py ocr path/to/cards/*.jpg --format cards --out shortcuts.md

# Entire folder (recursive) -> Markdown
python studio.py ocr ./screenshots --recursive --out notes.md

# Hindi + English images
python studio.py ocr ./hindi_imgs --lang eng+hin --out hindi_notes.md

# Lakh-scale / 100,000+ images (ultra-fast tessdata_fast + streaming JSONL + resume checkpoint)
python studio.py ocr /path/to/100k_images --recursive --fast --format jsonl --out dataset.jsonl --resume

# Android phone quick scans
python studio.py ocr --whatsapp --out whatsapp_ocr.md
python studio.py ocr --screenshots --out screenshots_ocr.md
python studio.py ocr --downloads --out downloads_ocr.md
```

## Key Architecture Details
- **Zero Disk Temp Files**: Preprocesses grayscale images in RAM (`Pillow` + `NumPy`), auto-inverts dark banner/header strips (`median < 115`) so light-on-dark UI headings read cleanly, and pipes raw `P5` PGM bytes straight to `tesseract stdin stdout`.
- **Lakh-Scale Constant Memory**: Bounded `ThreadPoolExecutor` sliding queue (`workers * 4` in flight) + streaming file flush + `.ckpt.jsonl` checkpoint resume keeps RAM under ~100 MB regardless of batch size.
- **Spatial Layout & Card Reconstruction**: `--format cards` parses Tesseract TSV bounding boxes `(left, top, width, height)` to pair left/right column `/shortcut` tags cleanly with their descriptions while ignoring left-gutter number badges.
- **Canonical Engine Path**: `📁 ⚙️ Core Engine/📁 📋 Planning & Prompts/img_to_text.py` (CLI aliases in `studio.py`: `ocr`, `img2text`, `img-to-text`, `extract-text`).
