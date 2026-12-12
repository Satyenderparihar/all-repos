# 📱 Satyanarayan Mobile Studio — v3 Master Production Engine

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9%20%7C%203.10%20%7C%203.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-7.1%20Ready-007808?style=for-the-badge&logo=ffmpeg&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Android%20Termux%20%7C%20macOS%20%7C%20Linux%20%7C%20Windows-FF6F00?style=for-the-badge)
![Google Flow](https://img.shields.io/badge/Google%20Flow-Nano%20Banana%202.1-4285F4?style=for-the-badge&logo=google&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

**The Master Autonomous 2D Video Director, Motion Graphics & Documentary Explainer Engine for Android Phone (Termux) & Desktop.**

[Quick Start](#-quick-start-guide) • [Architecture](#-repository-architecture) • [15 Style Engines](#-15-creative-style-engines) • [Documentation](#-master-documentation-directory)

</div>

---

## 🌟 What is Satyanarayan Mobile Studio?

**Satyanarayan Mobile Studio** is a production-grade, zero-cost video creation system engineered to run both on mobile devices (via Android Termux) and high-performance desktop environments (macOS, Linux, Windows). It transforms raw ideas and scripts into broadcast-quality 2D documentary explainers, true-crime investigations, modern stickman hybrid animations, hand-drawn doodle sketchbooks, and 8-bit retro arcade videos on complete autopilot.

---

## 🚀 Quick Start Guide

### 📱 Option 1: 1-Click Setup on Android Phone (Termux)
```bash
# 1. Download & run the 1-click mobile installer:
bash "📁 🛠️ Setup & Maintenance Scripts/setup_mobile.sh"

# 2. Start creating video projects:
python studio.py new "📁 🎬 Projects/🎬 My_Video"
cd "📁 🎬 Projects/🎬 My_Video"

# 3. Execute the full automated pipeline:
python studio.py voice && python studio.py plan && python studio.py prompts
python studio.py generate && python studio.py key && python studio.py render
```

### 💻 Option 2: 1-Click Setup on Windows PC
Double-click **`⚡ Start Satyanarayan Studio Automation.bat`** or run:
```bat
"📁 🛠️ Setup & Maintenance Scripts\ONE_CLICK_STUDIO_SETUP.bat"
```

### 🍏 Option 3: macOS / Linux Desktop
```bash
# 1. Run the turnkey installer:
bash "📁 🛠️ Setup & Maintenance Scripts/ONE_CLICK_STUDIO_SETUP.sh"

# 2. Run system selftest to verify all features:
python3 studio.py selftest --quick
```

---

## 🗂️ Repository Architecture

The repository is organized into dedicated, emoji-first category hubs with zero unnecessary clutter at the root level:

```text
Satyanarayan-Studio-Automation/
│
├── 📁 🎬 Projects/                              # Active & completed video projects (5 standard emoji subfolders each)
│   ├── 01_Overthinking_30s_Rule/                 # 🎬 Video, 🖼️ Thumbnails, 🎵 Audio, 🎨 Assets, 📝 Script & Project Files
│   ├── 02_Placebo_Money/
│   ├── 03_Compound_Rule/
│   ├── 04_Dopamine_Trap/
│   ├── 05_72_Hour_Rule_Japanese_Secret/
│   ├── 06_Binance_Scam_Exposed/
│   └── 🎬 Kinetic Portfolio Showcase/
│
├── 📁 🌟 Satyanarayan AI/                       # Master AI Books & Centralized Prompts Hub
│   ├── 📁 📚 Books/                             # AI textbooks, curricula & interactive roadmaps
│   │   └── 📁 📘 What is AI Books/              # 553-page Master Book, 24-Chapter Index & Intro
│   └── 📁 📝 Prompts/                           # Centralized Prompts Vault (ALL prompts & PDF books)
│       ├── Master_Prompts_Copy_Paste_Vault.md   # Ready-to-copy Master Prompts
│       ├── 📁 📚 Prompt Books & PDFs/           # 11 Curated Prompt Books (PDF & DOCX)
│       ├── 📁 🌊 Google Flow/                   # Video generation, 3D billboards & character sheets
│       ├── 📁 🤖 ChatGPT/                       # Copywriting, UGC video ads & 525+ prompt shortcuts
│       ├── 📁 🧠 Claude/                        # 13-Agent YouTube system, thumbnails & portraits
│       └── 📁 ⚡ DeepSeek/                      # DeepSeek-R1 reasoning & system architecture prompts
│
├── 📁 📚 Production Standards & Documentation/  # Categorized production rules, standards & guides
│   ├── 📁 📜 Core Agent Rules/                  # AGENT.md, AGENTS.md, CLAUDE.md, GEMINI.md, PERSISTENT_USER_RULES.md
│   ├── 📁 🎬 Production & Directorial Standards/# ENGINE_V2.md, CREATIVE_DIRECTOR.md, CHARACTER_MODE.md, etc.
│   ├── 📁 📖 Setup & Sync Guides/               # FOLDER_STRUCTURE_MAP.md, MOBILE_GUIDE.md, PC_MOBILE_SYNC_GUIDE.md
│   ├── 📁 📺 Video Tutorials & Setup Guides/    # Step-by-step Android/PC video guides & DeepX setup
│   └── 📁 🎬 Reels Scripts & Toolkits/          # Verbatim teleprompter scripts & GitHub toolkits
│
├── 📁 🎨 Style Reference Assets/                # Visual benchmark libraries (Vox, Stickman, Sticker, Host Sheets)
├── 📁 🛠️ Setup & Maintenance Scripts/           # 1-Click installers & PC-Mobile cross-sync utilities
├── 📁 🧩 Satyanarayan Extension/                # Dedicated Extension Hub (Browser Extension + 109 Extension Skills)
│   ├── 📁 🌐 DeepX Browser Extension/           # DeepX & Google Flow unpacked Chrome/Kiwi extension
│   ├── 📁 🎯 Extension Skills/                  # 109 IDE Extension Parity Skills (ext-*)
│   └── 📁 📦 Extension Packages/                # Packaged browser extension bundles
├── 📁 ⚡ Autonomous Studio Engines/              # Background daemons, audio mixer & trend radar
├── 📁 📦 Studio Archives & Backups/             # Categorized prototypes, skill packages, web demos & zip backups
│
├── 📁 🎵 Audio/                                  # Broadcast Foley sound effects & music beds
├── 📁 ⚙️ Core Engine/                            # Procedural Python, OpenCV, Auto-Organizer & Sync engine
├── 📁 🔤 Display Fonts/                          # Curated static display & Devanagari typography
├── 📁 🪝 Safety Hooks/                           # Flow guard rate-limiting anti-ban safety hooks
├── 📁 🧠 Manual Skills Hub/                      # Deduplicated categorized skills (01 to 06)
├── 📁 💾 Persistent Memory/                      # Persistent error database & trend intelligence
├── 📁 📜 Internal Scripts/                       # Internal stress-testing & rule-sync scripts
├── 📁 🎯 Native Skills/                          # Pure Native Studio & Video Agent Skills (0 extension clutter)
├── 📁 🎨 Creative Styles/                        # 15 Creative visual style engines + Style Blueprints
├── 📁 📐 Project Templates/                      # Project scaffolding starter templates
│
├── studio.py                                    # Master unified CLI entry point (`organize`, `sync`, `render`, etc.)
├── AGENTS.md                                    # Antigravity executive video director laws
├── CLAUDE.md                                    # Claude Code execution directives
├── GEMINI.md                                    # Google Gemini CLI configuration
├── README.md                                    # This master documentation
└── .gitignore                                   # Standard repository clean guard
```

---

## 🎨 15 Creative Style Engines

Every style provides custom palettes, fonts, layout slots, and procedural motion recipes configured via `"style"` in `EDIT.json`:

| Style Engine | Aliases | Visual Aesthetic & Theme |
| :--- | :--- | :--- |
| **`vox_documentary`** | `documentary`, `paper`, `vox` | Waxy paper collage, code-drawn analog clock sweeps, and tactical trajectory maps. |
| **`stickman_hybrid`** | `sticker`, `doodle`, `stickman` | Warm `#F8F6EF` paper canvas, bold black ink stickmen, and die-cut cutout stickers. |
| **`suspense_crime`** | `noir`, `crime`, `truecrime` | Dark chiaroscuro shadows, police measurement walls, and detective cork boards. |
| **`dark_psychology`** | `psychology`, `stoic`, `mind` | Greco-Roman marble sculptures, obsidian voids, and cognitive paradox traps. |
| **`scam_investigation`**| `scam`, `coffeezilla`, `fraud` | Leaked encrypted chat bubbles, red transaction drains, and cybernetic grids. |
| **`financial_heist`**  | `cash_burn`, `financial` | Giant live ticking cash-burn counters and plunging candlestick crash charts. |
| **`geopolitical_map`** | `geopolitical`, `borders`, `map`| Satellite terrain flyovers, shipping corridor traces, and military briefing HUDs. |
| **`kurzgesagt_science`**| `kurzgesagt`, `science`, `cosmic`| Deep cosmic nebulae, glowing planetary orbits, and exponential size comparers. |
| **`magnates_wealth`**  | `magnates`, `wealth`, `money` | Manhattan penthouses, massive steel bank vaults, and 24K gold bullion. |
| **`kinetic_typography`**| `kinetic`, `typography` | High-impact kinetic typography, word stacks, and animated counter heroes. |
| **`portfolio_showcase`**| `portfolio`, `dev_portfolio` | 3D glassmorphic cards, live IDE code terminal typing, and floating stack badges. |
| **`cute_toon`**        | `toon`, `cartoon`, `character` | 2D character host presenter walking, talking, and lip-syncing across parallax stages. |
| **`box`**              | `box`, `card`, `editorial` | Modern Bento-box grids, KPI metric cards, and comparison cards. |
| **`arcade`**           | `arcade`, `8bit`, `pixel` | Nostalgic pixel-art badges, arcade HP bars, and CRT scanlines. |
| **`cinematic`**        | `cinematic` | 2.39:1 CinemaScope letterbox bars and horizontal anamorphic cyan lens flares. |

---

## ⚙️ The Turnkey 8-Stage Pipeline (`studio.py`)

All production follows an automated, deterministic 8-step sequence:

1. **`python studio.py voice`** — Synthesizes spoken script via Cartesia AI TTS (`VO.wav`, `VO.tsv`, `WORDS.tsv`) with exact millisecond timestamps.
2. **`python studio.py plan`** — Calculates asset targets and rhythm from voiceover duration into `PLAN.md`.
3. **`python studio.py prompts`** — Validates and compiles shot definitions from `SHOTS.json` into `ELEMENTS.tsv` and `PROMPTS.md`.
4. **`python studio.py generate`** — Autonomously dispatches prompts to Google Flow with device-wide 0.5s–1.3s rate-limiting.
5. **`python studio.py key`** — Keys isolated props and characters on `#FF00FF` magenta with lossless alpha edge recovery and adaptive white contour outlines.
6. **`python studio.py check` & `sheet`** — QA validator checking text readability, layout slots, and generating `_stills/sheet.jpg`.
7. **`python studio.py mix`** — Mixes voiceover with dynamic sidechain music bed ducking (-18dB) and Foley SFX to broadcast -14 LUFS standard.
8. **`python studio.py render`** — Assembles all layers into the final high-definition `master.mp4` video.

---

## 📄 License & Credits
Authored & directed by **Satyanarayan Verma** for high-retention video creators worldwide. Free and open-source for personal and commercial production.
