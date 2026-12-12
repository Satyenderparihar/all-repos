# Roblox Style Video Skill — Universal 3D & DeepX Engine (`v2.3.0`)

One universal drop-in archive (`roblox-style-video-skill.zip`) that merges **100% of all features, assets, references, examples, and tooling** from:
- **`roblox-viral-video-studio`** (7-Step Zero-Effort Viral Wizard, Live 5-Topic Trend Radar, Highest-Views Outlier Script Cloner & Remodifier, 9-Platform Voice AI Formatter + direct **Cartesia Sonic** / **ElevenLabs** / **ai33.pro Fish Audio** TTS scripts, `@handle` Character Consistency Bible, Reference-Locked 4s–6s DeepX Google Flow Scenes, **12 Extraordinary 2D Motion-Graphic Systems**, CTR Launch Kit)
- **`blocky-shorts-skill` & `blocky-shorts-plugin`** (Full GPU/WebCodecs + 4GB-Mobile Three.js 3D Blocky Render Engine with **squash-and-stretch physics**, dynamic cape/ponytail flutter, **66 actions**, **38 props** including `portal`/`bomb`/`ghost`/`rocket`/`bigphone`, **29 expressions**, **11 Roblox sets**, directional `whip-*` transitions, 33 Original `.wav` SFX, InterDisplay Fonts, -14 LUFS Ducked Audio Mixing, Unicode/Devanagari & `$`/`%`/`#`-safe One-Word Captions, 5 Deep Reference Guides, 3 Complete Examples)
- **`scripts/studio_engine.py` Unified CLI Bridge** (`doctor`, `catalog`, `init`, `lines-to-story`, `lines-to-shots`, `deepx-pack`, `assemble-flow`, `tts-format`, `validate`, `verify`)

---

## Works Everywhere (Universal Install)

Unzip `roblox-style-video-skill.zip` (extracts cleanly to `roblox-style-video-skill/`):

| Platform | How to Install |
| :--- | :--- |
| **Claude.ai Skills** | Upload `roblox-style-video-skill.zip` directly under **Settings → Capabilities → Skills**. |
| **Claude Code Plugin** | Unzip, then run `/plugin marketplace add ./roblox-style-video-skill` and `/plugin install roblox-viral-video-studio@roblox-viral-video-studio-marketplace`. Use `/roblox-studio` or `/blocky-short`. |
| **Antigravity / `antigem_plugins`** | Unzip into your `antigem_plugins` root (uses `manifest.json` + `plugin.json`), paste `marketplace_entry.json` into `marketplace.json` if adding to a hub, and type **`start`**. |
| **Codex / OpenCode / Cursor / Gemini CLI** | Copy `roblox-style-video-skill/` into `~/.agents/skills/`, `~/.claude/skills/`, or your project skills folder (includes `SKILL.md`, `AGENTS.md`, `AGENT.md`, and `skills/roblox-viral-video-studio/SKILL.md`). |
| **Standalone Local CLI / Termux** | Unzip and run `python3 scripts/studio_engine.py doctor` right from inside `roblox-style-video-skill/`! |

---

## Quick Start — Unified Studio Engine CLI

```bash
# 1. Verify Node, Python, numpy, FFmpeg/FFprobe, Chrome, 3D engine, helper scripts & all 33 SFX
python3 scripts/studio_engine.py doctor
bash scripts/setup.sh

# 2. Browse all 11 sets, 38 props, 29 expressions, 66 actions, 12 FX, SFX & examples
python3 scripts/studio_engine.py catalog

# 3. Initialize a new hybrid project (creates story.json, LINES.tsv, SHOTS.json, EDIT.json, CHARACTER_BIBLE.md, .env.example)
python3 scripts/studio_engine.py init ./projects/my-viral-short --title "Never Blink Town" --ratio 9:16 --lang en --mode hybrid

# 4. Bridge LINES.tsv into 3D story.json & 4s-6s DeepX Google Flow pack (with @handles & <=24 batches)
python3 scripts/studio_engine.py lines-to-story ./projects/my-viral-short/LINES.tsv ./projects/my-viral-short/story.json --ratio 9:16
python3 scripts/studio_engine.py lines-to-shots ./projects/my-viral-short/LINES.tsv ./projects/my-viral-short/SHOTS.json --ratio 9:16
python3 scripts/studio_engine.py deepx-pack ./projects/my-viral-short --quality 1080p

# 5. Generate Voiceover or format clean TTS scripts (Cartesia Sonic / ElevenLabs / ai33.pro / Gemini / Sarvam / Edge-TTS)
python3 scripts/studio_engine.py tts-format ./projects/my-viral-short/LINES.tsv --engine all --out ./projects/my-viral-short/build/tts_pack.md
# Or direct API voiceover with word-level timing:
python3 scripts/cartesia_tts.py tts ./projects/my-viral-short --voice anuj --lang en
python3 scripts/bs.py align ./projects/my-viral-short --srt build/vo_words.srt

# 6. Strict zero-mistake audit (expressions, actions, held props, caption styles, Unicode captions, 4-6s Flow clips, DeepX schemas)
python3 scripts/studio_engine.py validate ./projects/my-viral-short

# 6b. (DeepX Flow Engine B) After generating/downloading clips via DeepX MCP, stitch + animated captions + -14 LUFS:
python3 scripts/studio_engine.py assemble-flow ./projects/my-viral-short --clips-dir ~/deepx_renders/my_viral_short

# 7. Render 3D preview sheet, render super-fast MP4 & run final verify QA gate:
node scripts/render.mjs check ./projects/my-viral-short
node scripts/render.mjs preview ./projects/my-viral-short --cols 6 --out sheet.jpg
python3 scripts/bs.py mix ./projects/my-viral-short

# Option A — Android Chrome Real Hardware GPU + WebCodecs (ZERO quality loss, 720p @ 30fps, WakeLock + 4GB auto queue):
node scripts/render.mjs browser ./projects/my-viral-short --clean
# Option B — Desktop/Remote GPU WebCodecs single-pass (~15x faster than real time!):
node scripts/render.mjs fast ./projects/my-viral-short --fast --workers 3 --clean
# Option C — 4 GB / 64 GB Termux Phone (--mobile: renders 540p, auto-sharpens to 720p @ 30fps, 4GB RAM caps + auto-clean):
node scripts/render.mjs fast ./projects/my-viral-short --mobile --clean
# Option D — Per-shot cached render (WebCodecs / binary pipe + instant stream-copy join):
node scripts/render.mjs shots ./projects/my-viral-short --workers 3
node scripts/render.mjs join ./projects/my-viral-short --clean

# 8. Compulsory post-render verification (ffprobe + start/end audio + -14 LUFS + 6-frame strip):
python3 scripts/studio_engine.py verify ./projects/my-viral-short
```

---

## Requirements (For Local 3D MP4 Rendering)
- **Node.js 22+** (or Node 18+ with `npm i ws`), **Python 3** (with `numpy`), **FFmpeg/FFprobe**, and **Chrome / Chromium** (run `bash scripts/setup.sh` to check & auto-install headless Chrome).
- **Android Termux:** `pkg install nodejs-lts ffmpeg python python-numpy chromium`, then `bash scripts/setup.sh`.
- **Windows:** Use `python` (not the Microsoft Store `python3` stub); in Git Bash pass Windows-style paths (`C:/...`) and set `CHROME_PATH` if Chrome isn't auto-detected.
- **Cloud AI Video Prompt mode (Engine B)** requires **zero local dependencies** until final FFmpeg stitching.

## Voice-Over API Keys
Store keys strictly inside your project's `.env` file (never in chat, Git, or story files):
```env
AI33_API_KEY=
AI33_VOICE_ID=fishaudio_
ELEVENLABS_API_KEY=
CARTESIA_API_KEY=
GEMINI_API_KEY=
```

## Credits & Licenses
- **three.js** (MIT License) — vendored in `engine/vendor/` with `THREE_LICENSE.txt`.
- **Inter Display** fonts (SIL OFL) — vendored in `engine/fonts/` with `INTER_LICENSE.txt`.
