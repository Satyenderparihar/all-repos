# 🎬 4 Hidden Open-Source GitHub Repos for AI Video & Motion Graphics

<div align="center">

![Open Source](https://img.shields.io/badge/Open--Source-100%25%20Free-brightgreen?style=for-the-badge&logo=github)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20Windows%20%7C%20Android%20Termux-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)
![AI Agents](https://img.shields.io/badge/AI%20Agents-Claude%20Code%20%7C%20Antigravity%20%7C%20Gemini-orange?style=for-the-badge)

**A curated, production-ready master repository containing 4 hidden, viral open-source tools that transform AI coding agents into broadcast-grade Motion Designers, Documentary Directors, and Vector Artists.**

*Extracted and reverse-engineered from viral engineering case studies ([Instagram Reel Breakdown](docs/REEL_ANALYSIS.md)).*

[Comparison Matrix](#-quick-comparison-matrix) • [Architecture Flow](#-architecture--production-pipeline) • [Tool Breakdown](#-detailed-tool-breakdown) • [1-Click Install](#-1-click-reproducible-installation)

</div>

---

## 📊 Quick Comparison Matrix

| # | Open-Source Tool | Category | Tech Stack | Output Format | Key Superpower |
|---|------------------|----------|------------|---------------|----------------|
| 1 | **[Bang Motion](#1--bang-motion)** | Browser Motion Graphics | HTML5, CSS, GSAP | Single `index.html` (60fps) | Numbers, kinetic typography & UI bumpers that look like real motion design, not PPT. |
| 2 | **[Vox Explainer](#2--vox-explainer)** | Editorial Documentary | FFmpeg, Python, PIL | MP4 / WebM (1080p) | Autonomous Vox-style textured paper collages, animated maps, forensic stamps & timelines. |
| 3 | **[Huashu Art Motion](#3--huashu-art-motion)** | Procedural Art Animation | SVG, Canvas, Shaders | SVG / HTML / WebGL | Animates classical Chinese paintings, Egyptian murals, and line art using pure vector code (`<path>`). |
| 4 | **[Claude Drawing](#4--claude-drawing--diagramming)** | AI Vector & Diagramming | XML, Draw.io, TypeScript | `.drawio`, SVG, PNG | Real-time stroke-by-stroke vector illustrations, system architecture, and technical mindmaps. |

---

## 🏗️ Architecture & Production Pipeline

```mermaid
graph TD
    User["👤 Creator / Prompt"] --> Director["🎬 AI Coding Agent (Claude Code / Antigravity / Gemini)"]
    
    Director -->|"Kinetic Typography & Numbers"| BM["⚡ Bang Motion (HTML/GSAP)"]
    Director -->|"Documentary & History Explainer"| VE["📰 Vox Explainer (Collage/Maps)"]
    Director -->|"Classical Art & Line Animation"| HAM["🎨 Huashu Art Motion (SVG/Canvas)"]
    Director -->|"Technical Diagrams & Whiteboard"| CD["📐 Claude Drawing (Draw.io/Vector)"]
    
    BM --> VideoOutput["🎥 Broadcast-Ready 60fps Web Animation & 4K/9:16 Video Master"]
    VE --> VideoOutput
    HAM --> VideoOutput
    CD --> VideoOutput
```

---

## 🛠️ Detailed Tool Breakdown

### 1. ⚡ Bang Motion
- **Upstream Repository:** [`bangtutorial/bang-motion`](https://github.com/bangtutorial/bang-motion)
- **What it does:** Turns your AI agent into an expert motion designer. Emits a single self-contained `index.html` file that runs at 60fps in any browser without needing heavy rendering software.
- **Best for:**
  - Product launch openers & countdown timers
  - Kinetic typography & dynamic quote reveals
  - Financial numbers, statistics & live growth tickers
- **Quickstart:**
  ```bash
  cd bang-motion
  # Open any template or launch the no-cache local server:
  python scripts/serve.py
  ```

---

### 2. 📰 Vox Explainer
- **Upstream Repository:** [`CK42BB/vox-explainer-skill`](https://github.com/CK42BB/vox-explainer-skill)
- **What it does:** Automates the complete signature "Vox Media" documentary aesthetic — textured waxy paper cutouts, historical split-screen evidence, animated nautical shipping lane lines, and typewriter stamps.
- **Best for:**
  - Video essays & investigative documentaries
  - Deep-dive educational history videos
  - Geopolitical breakdowns & animated world maps
- **Direct Agent Command:**
  > `"Generate a 60-second Vox documentary explainer about the history of the internet using paper collage aesthetic."`

---

### 3. 🎨 Huashu Art Motion
- **Upstream Repository:** [`alchaincyf/huashu-art-motion`](https://github.com/alchaincyf/huashu-art-motion)
- **What it does:** Procedural art motion engine that animates historical paintings, ink-wash scrolls, Egyptian hieroglyphs, and line-drawn artwork directly through vector mathematics and SVG paths (`<path d="...">`).
- **Best for:**
  - Cultural, mythology & classical art storytelling
  - Hand-drawn line animation & sketch reveals
  - High-aesthetic video backgrounds & interactive art pieces

---

### 4. 📐 Claude Drawing & Diagramming
- **Upstream Repository:** [`OpenAEC-Foundation/Draw.io-Claude-Skill-Package`](https://github.com/OpenAEC-Foundation/Draw.io-Claude-Skill-Package)
- **What it does:** 22 specialized skills and CLI validators that empower Claude Code and Antigravity to generate clean, production-grade Draw.io XML and SVG diagrams.
- **Best for:**
  - Cloud infrastructure & backend architecture diagrams
  - Process flowcharts & sequence diagrams
  - Mindmaps & system topologies

---

## 🚀 1-Click Reproducible Installation

### On Android (Termux) / Linux / macOS:
```bash
git clone https://github.com/Satyenderparihar/4-hidden-ai-video-repos.git
cd 4-hidden-ai-video-repos
chmod +x scripts/install.sh
./scripts/install.sh
```

### On Windows (CMD / PowerShell):
```cmd
git clone https://github.com/Satyenderparihar/4-hidden-ai-video-repos.git
cd 4-hidden-ai-video-repos
scripts\install.bat
```

The installer automatically registers `bang-motion`, `vox-explainer`, and `huashu-art-motion` into your local Claude Code (`~/.claude/skills/`) and Antigravity / Gemini (`~/.gemini/config/skills/`) skill directories.

---

## 📜 License

Each included tool carries its respective open-source license (primarily MIT). See individual folders for complete licensing terms.
