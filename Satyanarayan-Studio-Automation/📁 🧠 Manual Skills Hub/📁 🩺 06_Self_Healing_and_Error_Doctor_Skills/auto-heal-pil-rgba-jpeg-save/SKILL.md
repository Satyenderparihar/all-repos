---
name: auto-heal-pil-rgba-jpeg-save
description: Autonomous Self-Healing Skill for Pil Rgba Jpeg Save in Satyanarayan Studio. Automatically resolves PIL Image in RGBA mode cannot be saved directly as JPEG without converting to RGB mode..
---

# 🛡️ Pil Rgba Jpeg Save — Autonomous Self-Healing Skill

## 1. Problem Signature
- **Error ID**: `pil_rgba_jpeg_save`
- **Root Cause**: PIL Image in RGBA mode cannot be saved directly as JPEG without converting to RGB mode.

## 2. Automated Diagnostic Pattern
```
OSError: cannot write mode RGBA as JPEG
```

## 3. Proven Self-Healing Resolution
- **Resolution Strategy**: Convert image with .convert('RGB') before saving as JPEG.
- **Auto-Patch Code**:
```python
im = im.convert('RGB')
```

## 4. Inviolable Prevention Rule
Whenever this error pattern is encountered in any script, pipeline step, or chat session:
1. Apply the resolution above autonomously without interrupting the user.
2. Verify resolution with `python studio.py daily`.
3. Preserve clean logs in `memory/error_knowledge_base.json`.
