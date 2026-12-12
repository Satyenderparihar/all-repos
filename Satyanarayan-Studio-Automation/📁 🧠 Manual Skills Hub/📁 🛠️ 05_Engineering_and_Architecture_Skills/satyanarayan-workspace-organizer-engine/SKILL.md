---
name: satyanarayan-workspace-organizer-engine
description: Automated Zero-Numbering & Emoji-First Folder Organizer and Deep Identity Engine for Satyanarayan Studio. Enforces Rule 4 (Zero Deletion), Rule 5 (No Numbering + Contextual Emojis), Rule 11 (Skill & Engine Factory), and Rule 12 (Satyanarayan Identity). Automatically establishes the 5 standard emoji subfolders (🎬 Video, 🖼️ Thumbnails, 🎵 Audio, 🎨 Assets, 📝 Script & Project Files) for all projects.
---

# 📁 ⚡ Satyanarayan Workspace Organizer Engine

## Overview
This skill provides automated enforcement of **User Rule 4 (Strict Zero-Deletion Policy)**, **User Rule 5 (No Numbering Policy + Relevant Contextual Emojis)**, **User Rule 11 (Skill-First & Engine-First Factory Law)**, and **User Rule 12 (Permanent Creator Identity Law)** across the entire Satyanarayan Studio ecosystem.

## Core Rules Enforced
1. **Zero Numbering Policy**:
   - Strictly NO numbered prefixes like `1.`, `2.`, `01_`, `02_`, `06_` for any folders, subfolders, or files.
2. **Contextual Emoji Naming**:
   - Every folder must start with a relevant emoji:
     - `📁 🎬 Projects/`
     - `📁 🎬 Video/`
     - `📁 🖼️ Thumbnails/`
     - `📁 🎵 Audio/`
     - `📁 🎨 Assets/`
     - `📁 📝 Script & Project Files/`
3. **Strict Zero-Deletion Policy**:
   - Never use `rm`, `del`, `Remove-Item`, or `shutil.rmtree` on user files.
   - Any legacy, unformatted, or duplicate files are safely moved to `📦 Archived & Unused Projects/`.
4. **Permanent Creator Identity Law**:
   - Studio Name: **Satyanarayan Studio Automation**
   - Creator Name: **Satyanarayan Verma**
   - GitHub Remote: `https://github.com/Satyenderparihar/Satyanarayan-Studio-Automation.git`
   - Voice Identity: Satyanarayan Verma (`d76254b8-178a-4a36-8ce1-3f932acbefb5`)

## Standard Project Directory Architecture
Every active project inside `📁 🎬 Projects/<project_name>/` must have strictly these 5 subfolders:
```
📁 🎬 Projects/
  └── 🎬 <Project Name>/
        ├── 📁 🎬 Video/                  # Final master & preview MP4 exports
        ├── 📁 🖼️ Thumbnails/             # 16:9 YouTube 4K & 9:16 Shorts/Reels covers
        ├── 📁 🎵 Audio/                  # VO.wav, mix.wav, cues.tsv, LINES.tsv
        ├── 📁 🎨 Assets/                 # Raw/cut images, overlays, forensic evidence
        └── 📁 📝 Script & Project Files/ # EDIT.json, PLAN.md, PROMPTS.md, SHOTS.json
```

## Engine Usage
```bash
python core/satyanarayan_workspace_organizer.py
# Or via studio CLI:
python studio.py organize
```
