---
name: universal-studio-organizer
description: Universal Cross-Platform Studio & Hub Organizer for Satyanarayan Mobile Studio. Guarantees 100% parity between Mobile (Android Termux) and PC (Windows, Linux, macOS) with turnkey one-click folder organization, asset ingestion, rules/skills sync, and voice configuration.
---

# Universal Studio Organizer & Cross-Platform Parity Engine

The **Universal Studio Organizer** is the definitive turnkey folder management, asset ingestion, and AI configuration engine for **Satyanarayan Studio**. It eliminates manual setup, unzipping, or missing files between PC and Mobile.

---

## 🌟 The Core Problem Solved
Previously, running on PC required repetitive manual setup:
- Unzipping disparate archives (`Deepsh mobile studio.zip`, `SATYANARAYAN_STUDIO_COMPLETE_ALL_IN_ONE_PC.zip`).
- Manually placing master rules and skills into `~/.gemini/config/`.
- Folder paths differing between Android (`/storage/emulated/0/...`) and Windows/Linux.
- Missing audio stems, fonts, or templates on one device while present on the other.

**This engine guarantees 100% automatic parity across all devices in 1 click.**

---

## 🏗️ Canonical Architecture: Satyanarayan_Studio_Hub

Whether on PC or Mobile, all assets are organized into the unified **Satyanarayan Studio Hub** structure with clean emojis (category folders have **NO numbers**; sequential numbers are **strictly for video projects**):

```
Satyanarayan_Studio_Hub/
├── ⚡ Master_Installer/                       # 1-Click Turnkey Installers for PC & Mobile
│   ├── ONE_CLICK_STUDIO_SETUP.bat            # Double-click on Windows PC to set up everything
│   ├── ONE_CLICK_STUDIO_SETUP.sh             # 1-Click runner for Mobile Termux & Linux/macOS
│   ├── install_studio.bat                    # Alternative batch runner
│   ├── install_studio.sh                     # Alternative shell runner
│   ├── install_studio.py                     # Universal Python Organizer Engine
│   └── FOLDER_STRUCTURE_MAP.md               # Complete architecture guide
│
├── 🎬 Satyanarayan_Studio/                   # The Active Master Video & Audio Production Studio
│   ├── 📁 Exported_Videos/                   # Master rendered 1080p MP4 videos (Gallery clean)
│   ├── 🎬 Video_Projects/                    # All active & finished video projects with strict numbering
│   │   ├── 01_Overthinking_30s_Rule/         # Complete project assets & video
│   │   ├── 02_Placebo_Money/                 # Complete project assets & video
│   │   ├── 03_Compound_Rule/                 # Complete project assets & video
│   │   ├── 04_Dopamine_Trap/                 # Complete project assets & video
│   │   ├── 05_72_Hour_Rule_Japanese_Secret/  # Complete project assets & video
│   │   └── 06_Binance_Scam_Exposed/          # Complete project assets & video
│   ├── 🎙️ Audio_and_Voiceover/               # Cartesia voice stems (VO.wav, mix.wav, VO.tsv)
│   ├── 🖼️ Thumbnails/                        # Master 4K YouTube (16:9) & Shorts (9:16) covers
│   ├── 🎭 Host_and_Character_Sheets/         # 2D AI Host character turnaround sheets & poses
│   ├── 🔊 Sound_Effects_and_Foley/           # 201 Foley effects, SFX, risers, and sound beds
│   ├── 🔤 Fonts_and_Typography/              # 25 display & Devanagari fonts (Anton, Khand, Baloo)
│   ├── 📐 Scene_Templates_and_Recipes/       # 12 JSON scene recipes & storyboards
│   ├── 🎨 Video_Style_Engines/               # Style code engines & Reference galleries
│   │   ├── Style_Code_Engines/               # Python style engines (arcade, box, noir, vox, etc.)
│   │   ├── Stickman_Reference_Gallery/       # Stickman visual reference cards
│   │   ├── Sticker_Reference_Gallery/        # Cutout sticker visual reference cards
│   │   └── Vox_Reference_Gallery/            # Vox documentary visual reference cards
│   ├── 📜 Master_Production_Rules/           # Master Direct Directorial Rules (GEMINI.md, AGENTS.md)
│   ├── 🧠 Agent_Skills_Library/              # 219 Agent skills library & manual skills hub
│   └── 📦 Backup_Archives/                   # Safe backup storage of all original ZIP archives
│
├── 📦 Installed Via Repo/                    # All 9 Hubs Installed via GitHub Repositories
│   ├── 🛠️ Real_Engineering_Hub/              # 31 Matt Pocock Architecture, TDD & System Design Skills
│   ├── 🧰 Developer_Tools/                   # Agent-Reach, Scout, Scrapers & Automation tools
│   ├── 📚 Programming_Books_and_Resources/   # Curated developer books, cheatsheets & CS guides
│   ├── 📢 Social_Media_Funnel/               # YouTube, Instagram, and Shorts viral growth funnels
│   ├── 🧠 Meta_Skills/                       # Self-improving agent skills & cognitive loops
│   ├── 💾 AI_Memory_and_Context/             # Claude-Mem, Headroom & context compressors
│   ├── 🧬 App_Cloning_and_Replica/           # Full-stack app reverse-engineering & cloner skills
│   ├── 🌐 Free_AI_Gateway/                   # FreeLLMAPI (34+ free LLM providers, 635+ models)
│   └── 📖 Digital_Publishing_and_KDP/        # Automated book & publication generators
│
├── 🌊 Google_Flow_Prompts/                   # Google Flow & Imagen prompt templates & HTML viewer
├── 📱 Mobile_Studio_Original/                # Unzipped Standalone Archive from Mobile (2,147 files)
├── 💻 PC_Studio_Complete/                    # Unzipped Standalone Archive from PC (5,954 files)
└── 🧩 Satyanarayan_Extension/                # DeepX & Google Flow Extension packages & guide
```

---

## 🚀 1-Click Turnkey Execution

### 💻 On Windows PC:
Open `⚡ Master_Installer` and simply double-click:
```cmd
ONE_CLICK_STUDIO_SETUP.bat
```
Or run via Command Prompt / PowerShell:
```cmd
python core\universal_studio_organizer.py
```

### 📱 On Mobile (Android Termux):
Run:
```bash
python3 studio.py organize
```
Or:
```bash
bash /storage/emulated/0/Satyanarayan_Studio_Hub/"⚡ Master_Installer"/ONE_CLICK_STUDIO_SETUP.sh
```

---

## ⚡ What Happens During Execution

1. **Installed Via Repo Consolidation**: Detects all 9 external git repository hubs and consolidates them inside `Installed Via Repo/` with clean emojis (no folder numbers).
2. **Top-Level Hub Standardization**: Standardizes the master hub with clean category names and emojis (no folder numbers).
3. **Internal Studio Standardization**: Category folders for video projects, voiceovers, thumbnails, characters, sound effects, fonts, templates, styles, rules, and skills with emojis (no folder numbers).
4. **Video Projects Organization**: Moves all active video projects into `🎬 Video_Projects/` with sequential numbering (`01_`, `02_`, etc.) and standard subfolders (`01_Video`, `02_Thumbnails`, etc.).
5. **Archive & Trash Management**: Moves all loose `.zip` files into `📦 Backup_Archives/` and purges Android `.trashed-*` files.
6. **Rules & Skills Parity**: Automatically mirrors all AI rules into `~/.gemini/config/rules/` and skills into `~/.gemini/config/skills/`.
7. **Cartesia Voice Setup**: Sets `Satyanarayan Verma` as the default neural voice environment on both PC and Mobile.
8. **Clean Android Gallery**: Places `.nomedia` files in all media folders to keep the phone gallery 100% clean.
