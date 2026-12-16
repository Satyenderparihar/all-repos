# 🎬 Reference Video Style Matcher & Auto Video Editor

[![License: MIT](https://img.shields.io/badge/License-MIT-purple.svg)](LICENSE)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![FFmpeg: 6.0+](https://img.shields.io/badge/FFmpeg-6.0%2B-red.svg)](https://ffmpeg.org/)
[![Platform: Android | Linux | macOS | Windows](https://img.shields.io/badge/Platform-Android%20%7C%20Linux%20%7C%20macOS%20%7C%20Windows-green.svg)]()
[![Agent Skills: Portable](https://img.shields.io/badge/Agent%20Skills-Portable%20SKILL.md-orange.svg)]()

> 🚀 **Reverse-engineer any reference video into a standalone, reusable AI Video Style Template Skill (`SKILL.md` + `style_profile.json`), and automatically edit raw footage to match that exact visual and sonic grammar—without ever needing the original reference video again.**

---

## 📌 Architecture & End-to-End Pipeline

```mermaid
flowchart TD
    A["🎬 Reference Video (MP4 / Reel / Short)"] --> B["⚙️ analyze_reference.py"]
    B --> C["📊 Quantitative Telemetry (style_telemetry.json)"]
    B --> D["🖼️ Visual Keyframe Contact Sheets (4x4 Grid)"]
    
    C & D --> E["🛠️ build_style_skill.py"]
    E --> F["📦 Portable Style Skill (SKILL.md + style_profile.json)"]
    
    F --> G["🔗 Global Agent Registry (~/.gemini/config/skills/ or ~/.claude/skills/)"]
    
    H["📹 Raw Footage / Phone Recording"] --> I["⚡ auto_video_editor.py"]
    F --> I
    I --> J["🎥 Broadcast-Grade Master MP4 (1080x1920 / 1440x2560, -14 LUFS, Grade, Captions)"]
```

---

## ✨ Features

- **🔬 Quantitative Telemetry Extraction**:
  - Automatically measures aspect ratio, frame rate, container, bitrate, and cut cadence (cuts/min, shot duration percentiles).
  - Analyzes luminance, highlight contrast span, saturation, warmth ratio ($R/B$), and extracts a 5-color dominant hex palette.
  - Generates full-video 4x4 timestamped contact sheets and extracts keyframe hooks (`hook_00.jpg`, `mid_50pct.jpg`, `late_80pct.jpg`).
  - Measures integrated loudness (`-14.0 LUFS`), True-Peak ceiling (`dBTP`), and speech silence events.

- **📦 Standalone Portable Style Skills**:
  - Compiles telemetry into a self-contained Style Template Skill (`SKILL.md` + `style_profile.json` + `reference_style.md`).
  - Zero reference video dependency: once compiled, any AI Agent (Antigravity, Claude Code, Codex, OpenCode, Cursor, Hermes) can apply the style anywhere.

- **🎨 1-Click Autonomous Video Editor**:
  - Automatically smart-crops, rescales to 9:16 vertical full-bleed, applies custom FFmpeg color grade curve, normalizes audio to `-14 LUFS`, and exports a broadcast-ready MP4.

- **📱 Universal Cross-Platform Support**:
  - Runs natively on **Android (Termux / AntiGem)** with Pillow/FFmpeg fallbacks, as well as Linux, macOS, and Windows 11.

---

## 🚀 1-Click Installation & Setup

### Linux, macOS & Android (Termux / AntiGem)
```bash
git clone https://github.com/Satyenderparihar/reference-video-style-matcher.git
cd reference-video-style-matcher
chmod +x install.sh
./install.sh
```

### Windows 11 / 10
```cmd
git clone https://github.com/Satyenderparihar/reference-video-style-matcher.git
cd reference-video-style-matcher
install.bat
```

> ⚡ **Future 1-Word "Install" Protocol**: Whenever an AI agent or developer says `"install"` or `"restore"` in this repository, running `./install.sh` (or `install.bat`) automatically installs dependencies and symlinks skills into all local agent directories.

---

## 🛠️ Step-by-Step Usage Guide

### Step 1: Ingest & Analyze Any Reference Video
Pass any downloaded reference video (Reel, Short, or TikTok):
```bash
python scripts/analyze_reference.py path/to/reference.mp4 --out analysis/
```
Output:
- `analysis/style_telemetry.json` (technical metrics, pacing curve, color numbers, audio LUFS)
- `analysis/frames/contact_sheet.jpg` (4x4 timestamped grid overview)
- `analysis/frames/hook_00.jpg`, `mid_50pct.jpg`, `late_80pct.jpg`

### Step 2: Compile a Standalone Style Template Skill
```bash
python scripts/build_style_skill.py \
  --telemetry analysis/style_telemetry.json \
  --name "custom-creator-style" \
  --out skills/ \
  --install-global
```
This generates:
- `skills/custom-creator-style/SKILL.md`
- `skills/custom-creator-style/style_profile.json`
- `skills/custom-creator-style/reference_style.md`
- Copies the skill globally to `~/.gemini/config/skills/` and `~/.claude/skills/`.

### Step 3: Automatically Edit Raw Footage
Edit any raw phone or screen recording into the saved style:
```bash
python scripts/auto_video_editor.py \
  --raw path/to/raw_video.mp4 \
  --style skills/ved-ai-style/style_profile.json \
  --out output/master_reel.mp4
```

---

## 🌟 Real-World Benchmark: Ved AI Video Style (`ved-ai-style`)

Included out-of-the-box in `skills/ved-ai-style/` is the full style profile reverse-engineered from the viral AI video editor Reel by `@vedvijaywargiya` (`https://www.instagram.com/reel/DfsBo26SIhX/`):

| Parameter | Extracted Benchmark Value |
|---|---|
| **Aspect Ratio & Canvas** | 9:16 Vertical (`1440x2560`), 30 fps, `full_bleed` laptop POV |
| **Pacing & Cadence** | Single-take dynamic screen recording + live playback reveal |
| **Top Hook Header** | Rounded Purple Pill (`#7B2CBF`): `RIP Video Editors 🤯😱` |
| **Top Sub-Badge** | Rounded White Pill (`#FFFFFF`): `Complete AI Editing Free` |
| **Caption Typography** | `Inter / Montserrat / Arial Black` 900, `UPPERCASE`, 3–4 words/chunk |
| **Active Keyword Pill** | Vibrant Purple Container (`#7B2CBF`) with white text + 5px black stroke |
| **Color Grading Filter** | `eq=contrast=1.08:brightness=0.00:saturation=1.00,curves=all='0/0.06 0.25/0.25 1/1',unsharp=5:5:0.40:5:5:0.0` |
| **Audio Loudness** | Integrated `-14.0 LUFS`, True Peak `-5.4 dBTP`, Vocal Cadence `~165 WPM` |

---

## 📂 Repository Structure

```
reference-video-style-matcher/
├── README.md                      # Complete architectural and usage guide
├── install.sh                     # 1-Click setup script (Linux / Termux / macOS)
├── install.bat                    # 1-Click setup script (Windows)
├── requirements.txt               # Lightweight Python dependencies (Pillow, numpy, scipy)
├── package.json                   # NPM metadata & task runner scripts
├── .gitignore                     # Clean ignore rules (excludes heavy raw media)
├── scripts/
│   ├── analyze_reference.py       # Telemetry & keyframe contact-sheet extractor
│   ├── build_style_skill.py       # Style Template Skill compiler
│   └── auto_video_editor.py       # 1-Click autonomous FFmpeg video editor
├── skills/
│   ├── reference-style-matcher/   # Core Agent Skill definition & guidelines
│   └── ved-ai-style/              # Pre-compiled viral reference style template
├── templates/
│   └── template_skill_schema.md   # Schema specifications for custom style skills
└── examples/
    └── ved_ai_reel/
        ├── style_telemetry.json   # Real-world extracted JSON telemetry
        └── frames/                # Contact sheet and hook keyframes
```

---

## 📄 License

MIT License. Open-source and free for commercial and personal creators. Maintained by [Satyanarayan Verma (@Satyenderparihar)](https://github.com/Satyenderparihar).
