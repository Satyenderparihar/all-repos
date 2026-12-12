---
name: autopilot-video-runner
description: The ultimate 1-click end-to-end automated video production engine for Satyanarayan Studio. Takes any topic, concept, or raw notes and autonomously executes the complete pipeline without manual intervention — from script drafting and Satyanarayan Verma neural voiceover to Google Flow asset generation, chroma keying, 1.1s visual beat timeline assembly, -14 LUFS audio mastering, and final 1080p rendering directly into the phone's gallery. Use when the user requests "autopilot video", "auto video", "one click video", "poora video bana do", "automatic video", "video generate karo", or simply provides a topic and asks to make a complete video.
---

# Autopilot Video Runner — 1-Click Autonomous Production Engine

The `autopilot-video-runner` skill enables Antigravity to act as a 100% autonomous Production Director. When given a topic or concept, it eliminates all manual multi-step back-and-forth by executing the full 7-phase production sequence on complete autopilot.

---

## ⚡ Core Operational Principles

1. **Zero User Friction**: The user provides only a topic (or rough notes) and preferred aspect ratio (9:16 or 16:9). Antigravity handles 100% of the scripting, voiceover, asset generation, editing, mixing, and rendering.
2. **Default User Voice**: Always synthesizes voiceover using the user's official cloned voice:
   `--voice satyanarayan` (`d76254b8-178a-4a36-8ce1-3f932acbefb5`).
3. **No Personal Photos By Default**: Visuals are generated exclusively through Google Flow AI (`🍌 Nano Banana 2.1` / `Pro` / `Imagen 3`) with crisp chroma-keying and minimalist Apple-launch aesthetic, unless explicitly instructed otherwise.
4. **Self-Healing & Auto-Retry**: Automatically catches client network timeouts, recovers gracefully from Flow rate limits via pacing ledger, and skips already generated assets (`flow_manifest.json`).

---

## 🚀 The 7-Phase Autonomous Execution Pipeline

```text
[Topic / Notes]
       │
       ▼
1. Auto-Slug & Project Setup (`studio.py new <slug> --aspect <ratio>`)
       │
       ▼
2. High-Retention Script Formulation (`LINES.tsv` - 12 to 16 lines, ~90-100s)
       │
       ▼
3. Voiceover Synthesis (`studio.py voice --voice satyanarayan`)
       │
       ▼
4. Visual Asset Formulation & Flow Generation (`studio.py prompts` -> `studio.py generate`)
       │
       ▼
5. Magenta Chroma-Keying & Soft Shadows (`studio.py key`)
       │
       ▼
6. Creative Director Timeline Assembly (`EDIT.json` -> `studio.py check` -> `sheet`)
       │
       ▼
7. Broadcast Audio Mastering & 1080p Final Render (`studio.py mix --autocues` -> `studio.py render`)
       │
       ▼
[Final 1080p Master Video Exported to Downloads & Satyanarayan_Studio]
```

---

## 🛠️ Phase-by-Phase Technical Specification

### Phase 1: Project Initialization
Determine aspect ratio from user request (`9:16` for Shorts/Reels, `16:9` for Documentary Widescreen).
Create a clean kebab-case project folder:
```bash
python studio.py new <slug> --aspect <16:9 | 9:16>
cd <slug>
```

### Phase 2: High-Retention Script Formulation (`LINES.tsv`)
- Draft 12 to 16 spoken lines in natural, spoken Hinglish/Hindi.
- Follow the 3-Act Energy Arc:
  - **Act 1 (00:00 - 18s)**: 3-second golden hook, pattern interrupt, core mystery.
  - **Act 2 (18s - 75s)**: Scientific breakdown, counter-intuitive insight, 3 actionable steps.
  - **Act 3 (75s - 98s)**: Decisive resolution, punchy takeaway, call to action.
- Write cleanly to `LINES.tsv` with `0.4s` natural gap between lines.

### Phase 3: Neural Voice Synthesis
Run voice synthesis using the user's permanent cloned voice:
```bash
python studio.py voice --voice satyanarayan
```
Validates exact word timestamps in `WORDS.tsv` and `VO.tsv`.

### Phase 4: AI Asset Planning & Paced Flow Dispatch
Formulate visual shots matching every spoken beat:
```bash
python studio.py plan --style box --pace fast
python studio.py prompts
python studio.py generate
```
The Flow guard paces prompts 1.3s apart to guarantee zero `PUBLIC_ERROR_UNUSUAL_ACTIVITY` errors.

### Phase 5: Autonomous Keying & Outlining
Extract transparent PNG props from `#FF00FF` magenta:
```bash
python studio.py key
```
Applies adaptive die-cut white contour outlines and unclipped two-tier soft shadows into `elements/cut/`.

### Phase 6: Timeline Assembly & Creative Variety Gate
Write `EDIT.json` following the 14 Inviolable Master Laws:
- Visual event every 1.0 - 1.4s (80+ beats per 100s).
- At most 2 rubber stamps per video; rotate `tab`, `tape`, `scrawl`, `seal`.
- No two consecutive scenes use the same layout.
- Zero tofu boxes (`▯▯`) — sanitize Devanagari and Latin text.
- Verify with QA check and generate contact sheet:
```bash
python studio.py check
python studio.py sheet
```

### Phase 7: Sound Design & Final Master Render
Auto-populate dynamic BGM and tactile Foley SFX (whooshes, pops, typewriter, sub-bass drops) and master to -14 LUFS:
```bash
python studio.py mix --autocues
python studio.py render
```

---

## 📱 Final Output & Delivery
Upon completion, the engine automatically exports:
1. Direct isolated video project folder to `/storage/emulated/0/Satyanarayan_Studio/<Project_Name>/` with 5 dedicated subfolders:
   - `01_Video/` (Only final `.mp4` video files)
   - `02_Thumbnails/` (Only 16:9 thumbnails, 9:16 vertical covers, feed previews)
   - `03_Audio/` (Only voiceover, mix, cues)
   - `04_Assets/` (Only cutouts, raw generations, character references)
   - `05_Script_and_Project_Files/` (Only `LINES.tsv`, `EDIT.json`, `PLAN.md`, `SHOTS.json`, etc.)
   *(Strictly ZERO common dumping grounds like 01_Exported_Videos)*
2. Clean organized download export to `/storage/emulated/0/Download/<Project_Name>/` (with `Video/` and `Thumbnails/`).
3. Antigravity presents the user with:
   - Direct clickable file links.
   - Embedded Visual Contact Sheet (`video_contact_sheet.jpg`).
   - Short, elegant Hindi delivery message.
