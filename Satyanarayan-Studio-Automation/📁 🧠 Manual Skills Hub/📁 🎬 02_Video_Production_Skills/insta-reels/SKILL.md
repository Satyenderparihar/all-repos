---
name: insta-reels
description: Master engine for producing viral 9:16 vertical Instagram Reels, YouTube Shorts, and TikTok explainer videos end-to-end. Covers high-retention 3-second visual hooks, rapid 1.0-1.4s editing pace, 9:16 mobile safe zones, dynamic kinetic captions with active word highlighting, broadcast sound design, Cartesia TTS voiceover (including Satyanarayan Verma cloned voice), and Google Flow AI asset generation. Use when the user requests "Instagram reel", "insta reel", "create reel", "make a reel", "YouTube shorts", "tiktok video", "viral shorts", "9:16 video", or "reels banao".
---

# Instagram Reels & Viral Shorts Production Engine (9:16)

This skill provides an end-to-end directorial framework to transform concepts, scripts, and topics into viral, broadcast-quality 9:16 vertical videos optimized for **Instagram Reels**, **YouTube Shorts**, and **TikTok**.

---

## ⚡ The 4 Pillars of Viral 9:16 Short-Form Content

### 1. The 3-Second Golden Hook (Pattern Interrupt)
- The first 3 seconds decide 85% of viewer retention. Never start with greetings ("Hello guys", "Aaj hum baat karenge").
- Open immediately with a punchy pattern interrupt:
  - High-contrast visual slam + tactile sub-drop or riser SFX.
  - Provocative question or contrarian statement: *"99% लोग यह गलती करते हैं..."* / *"अगर आपका दिमाग रात को नहीं सोता..."*
  - Bold neon keyword pill or kinetic headline in the upper-third.

### 2. High-Density Visual Rhythm (1.0 - 1.4s Cuts)
- Attention span on mobile is hyper-compressed. Never allow more than 1.6s of static screen time.
- Alternate visual densities:
  - **Beats**: A new visual entrance (sticker, text reveal, stat counter, or camera move) every 1.0s to 1.4s.
  - **Camera**: Dynamic spring pops (`punch_in`, `zoom_in`), subtle drift, or smooth whip pans between scenes.

### 3. 9:16 Safe Zones & Mobile Framing
- Always respect phone notches, side button rails, and app bottom marquee.
- Consult `references/safe-zones.md` for exact pixel coordinates:
  - Top `180px`: Clear of status bars / headers.
  - Bottom `360px`: Clear of captions, audio titles, and account tags.
  - Right `150px`: Clear of like/comment/share icons.
  - All critical graphics, numbers, and focal subjects stay centered in the `870px × 1380px` active canvas.

### 4. Broadcast Audio & Active Kinetic Captions
- **Voiceover**: Cartesia Neural TTS with exact word-by-word timestamps (`WORDS.tsv`).
  - User Cloned Voice: `--voice satyanarayan` (`d76254b8-178a-4a36-8ce1-3f932acbefb5`).
- **Sound Design**: Ducked energetic BGM (-18dB during voice) + tactile Foley SFX (whooshes, pops, typewriter, sub-bass drops) on every visual entrance.
- **Captions**: Boxed or glowing high-contrast subtitle band with active word highlighting.

---

## 🚀 End-to-End Production Protocol

### Step 1: Project Setup (9:16 Aspect Ratio)
Initialize a new 9:16 vertical project:
```bash
python studio.py new <project_slug> --aspect 9:16
cd <project_slug>
```

### Step 2: High-Retention Scripting (`LINES.tsv`)
Structure 45–60 seconds of spoken dialogue (10–14 punchy lines, ~120–160 words).
Format tab-separated in `LINES.tsv`:
```tsv
id	text	gap
01	अगर आपका दिमाग रात को रुकने का नाम नहीं लेता, तो यह वीडियो आपके लिए है।	0.3
02	साइकोलॉजी कहती है कि इसे एनालिसिस पैरालिसिस कहते हैं।	0.3
...
```

### Step 3: Neural Voiceover Synthesis
Synthesize broadcast voiceover with exact microsecond timestamps:
```bash
python studio.py voice --voice satyanarayan
```
Generates `VO.wav`, `VO.tsv`, and `WORDS.tsv`.

### Step 4: Asset Planning & Shot Formulation (`SHOTS.json`)
Plan 9:16 full-bleed vertical backdrops and `#FF00FF` magenta cutout props:
```bash
python studio.py plan --style box --pace fast
python studio.py prompts
```

### Step 5: AI Asset Generation & Keying (Google Flow)
Submit prompts to Google Flow and auto-key cutout props into `elements/cut/`:
```bash
python studio.py generate
python studio.py key
```

### Step 6: 9:16 Timeline Assembly (`EDIT.json`)
Compose vertical scenes using 9:16 optimized layouts:
- `stat_hero`: Giant centered countdown/number.
- `kpi_row`: Stacked metric cards.
- `numbered_list`: Vertical 3-step action checklist.
- `hero`: Top-weighted title + center visual.

### Step 7: QA Check & Visual Sheet Inspection
Validate timing, zero slot collisions, and inspect the contact sheet:
```bash
python studio.py check
python studio.py sheet
```

### Step 8: Audio Mastering & Master Render
Mix audio to -14 LUFS and render full 1080×1920 vertical video:
```bash
python studio.py mix --autocues
python studio.py render
```

Output is exported directly to:
`/storage/emulated/0/Satyanarayan_Studio/<slug>/01_Video/<slug>_Master_9x16.mp4`
(and covers to `/storage/emulated/0/Satyanarayan_Studio/<slug>/02_Thumbnails/`)
*(Zero common dumping grounds like 01_Exported_Videos)*

