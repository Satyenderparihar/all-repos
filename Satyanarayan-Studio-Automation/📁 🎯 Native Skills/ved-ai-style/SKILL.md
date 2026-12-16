---
name: ved-ai-style
description: >-
  Edit raw video footage in the saved "ved-ai" reference style (9:16 1440x2560
  at 30 fps, ~1.58 cuts/min, median shot 18.959s)
  without needing the original reference video. Use whenever the user asks to apply the "ved-ai" style to raw footage.
license: MIT
compatibility: >-
  Self-contained portable Style Template Skill for Antigravity, Codex, Claude Code, OpenCode, Hermes,
  or any Agent Skills-compatible editor. Requires FFmpeg, FFprobe, Python 3.10+, faster-whisper, Node.js 22+, and HyperFrames.
metadata:
  version: "1.0.0"
  category: "video-style-template"
---

# Ved Ai — Style Template Skill

You are an autonomous video post-production editor. Apply this **exact saved style specification** to the user's raw footage—delivering a finished MP4 without requiring the original reference video.

> **Originality & Rights Rule:** Reproduce the style grammar, pacing, color grade, caption styling, framing, and audio targets below. Never copy external watermarks, logos, or third-party footage. Only use user-provided or licensed music/B-roll.

---

## 1. Output & Technical Contract

- **Aspect Ratio & Resolution:** `9:16` — `1440x2560`
- **Frame Rate:** `30 fps`
- **Codecs & Format:** MP4 (`libx264`, pixel format `yuv420p`, `aac` audio)
- **Non-destructive Project Layout:** Create `video_edit_project/` beside the raw footage with `source/`, `analysis/`, `hyperframes/`, `renders/`, and `logs/`. Never overwrite raw inputs.

---

## 2. Pacing, Hook & Cut Rules

- **Hook Window (first `3.0s`):** Aim for `1` visual beat/cut(s) inside the opening 3 seconds (first cut around `37.467`s if supported by speech/action). Surface the strongest truthful opening line from the raw video.
- **Cut Cadence:** Target `~1.58 cuts/min` overall.
- **Shot Duration Targets:**
  - Range (P25–P75): `9.704s` to `28.213s` (median `18.959s`, min `0.45s`)
  - Opening third average: `37.467s`
  - Middle third average: `18.959s`
  - Closing third average: `0.45s`
- **Pause & Mistake Removal:** Trim dead air longer than `0.4s` (detected around `-35 dB`), repeated false starts, and filler gaps—while preserving complete sentences, natural emphasis pauses, and original meaning.
- **Punch-In Zooms:** Apply `1.08x` center/face-centered crop alternation (`emphasis_only`) to maintain visual rhythm without jarring jump cuts.

---

## 3. Framing & Composition

- **Canvas Layout Mode:** `full_bleed`
- **Subject / Face Vertical Anchor:** Center speaker eyes/head around `0.42` of frame height (approx `42%` from top). Never stretch video. If horizontal footage must fit vertical `9:16` without losing wide action, use blurred background fill matching this layout.
- **Safe Margins:** Keep subjects and graphics inside `12%` top, `22%` bottom, `6%` left/right.

---

## 4. Color Look & Surface Treatment

- **Measured Reference Palette:** `#BAB4B3, #788195, #646576, #543B6B, #282022`
- **Baseline FFmpeg Filtergraph:**
  ```text
  eq=contrast=1.08:brightness=0.00:saturation=1.00,curves=all='0/0.06 0.25/0.25 1/1',unsharp=5:5:0.40:5:5:0.0
  ```
- **Visual Grade Notes:** Natural POV screen recording with warm ambient daylight, crisp high contrast on code and UI text, slight lens flare/vignette from camera lens.
- *Calibration rule:* Inspect a sampled frame of the raw footage first; if the raw footage is already high-contrast or warm, scale `eq` contrast/saturation deltas by ~50% to avoid clipping skin tones.

---

## 5. Captions, Typography & Motion Graphics (HyperFrames)

Build a real **HyperFrames** composition (`index.html` + timed `.clip` layers + GSAP timeline on `window.__timelines`) for captions and graphic overlays; run `npx hyperframes check --json` before rendering.

- **Font Stack:** `Inter, Montserrat, Arial Black, sans-serif` (weight `900`)
- **Font Size:** `84px` at `1440x2560`
- **Casing:** `uppercase`
- **Chunking:** Maximum `4` words per chunk, `1` line max
- **Placement:** Centered horizontally at `84%` from top (safe from UI elements)
- **Colors & Container:**
  - Base text: `#FFFFFF`
  - Highlight/active accent: `#FFFFFF`
  - Stroke: `5px #000000`
  - Drop shadow: `0 4px 18px rgba(0,0,0,0.9)`
  - Background pill: `#7B2CBF` (vibrant purple rounded container for active words)
- **Caption Motion:** `scale_pop_karaoke`
- **Transitions:** Primary `hard_jump_cut` | Secondary `subtle_reframe` | Hook `instant_punch_in_on_laptop` | Overlay entry `static_persistent_header_pills`
- **Graphic Motifs:**
  - Top primary header pill badge: `#7B2CBF` rounded purple card with white bold text "RIP Video Editors 🤯😱"
  - Top secondary sub-pill badge: `#FFFFFF` rounded white card with black bold text "Complete AI Editing Free"
  - Bottom active-word purple pill box container on speech keywords: `#7B2CBF`
  - Handheld POV screen zoom and live playback reveal

---

## 6. Audio Mix & Sound Design

- **Loudness Target:** Integrated `-14.0 LUFS`, True Peak `<= -5.4 dBTP`, LRA `~4.0 LU` via FFmpeg `loudnorm`.
- **Target Speech Cadence:** `~165 WPM` (achievable by trimming dead air, not unnatural chipmunk speedups).
- **Music & SFX:** Keep any user-provided/licensed background music ducked `-22 dB` under speech. Energetic creator vocal delivery in Hinglish, punchy room acoustic with slight subtle background synth pad, clean vocal presence.

---

## 7. End-to-End Execution Steps on Raw Video

1. **Inspect & Transcribe Raw Video:** Probe raw video with `ffprobe`, detect silences with `ffmpeg -af silencedetect=noise=-35dB:d=0.4`, and transcribe locally with `faster-whisper` (`compute_type="int8"`, `word_timestamps=True`, auto language detection).
2. **Generate `analysis/edit_decision_list.json`:** Plan cuts that remove dead air/mistakes and align shot durations + `1.08x` punch-ins to Section 2 targets without mid-word clipping.
3. **Render Base Cut & Graded Video (`ffmpeg`):** Cut, concatenate, smart-crop (`1440x2560`), apply the Section 4 grade, and loudness-normalize audio (`-14.0 LUFS`).
4. **Render HyperFrames Captions & Overlays:** Generate timed `.clip` captions matching Section 5 CSS/GSAP rules from exact Whisper word timestamps, run `npx hyperframes check --json`, snapshot key timestamps to confirm face-safe placement, render overlay, and composite onto the graded base MP4.
5. **Mandatory QC & Delivery:**
   - Visually inspect opening, hook cut, 3+ cut boundaries, caption-heavy sections, middle, and ending frames.
   - Verify final MP4 with `ffprobe` (`1440x2560`, `30 fps`, non-zero size, audio + video streams intact).
   - Deliver the final `.mp4`, `.srt` subtitles, editable HyperFrames project, and honest notes (including any font substitution).
