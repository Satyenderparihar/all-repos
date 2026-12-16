# Asset plan — style **sticker** — 1.9 min, 17 lines

A new visual beat every **6.7 s** → **18 beats**. How they are realised:

| kind | beats | what it is |
|---|---|---|
| **scene** | 0 | full-frame generated image (wide / medium / close / detail) |
| **asset** | 14 | isolated cut-out on magenta (portrait, map, document, prop, ...) |
| reuse | 1 | camera cut / crop of an image you already have: **no new image** |
| text | 3 | title, number, counter, chart, note: **no image** |

**Images to generate: 14** (one dedicated prompt each, no two alike).
Flow time: ~0.3 min to submit at 1.3 s apart + ~2 min for the last ones to finish.

Rules for SHOTS.json: every image shot needs `line`, `cue` (a word spoken in that line), `archetype`, and for scenes `size`. Run `python studio.py lint` before `prompts`: it rejects duplicates and weak variety.

## 🎬 Claude Video Director Blueprint (Universal Production Engine)

### 1. Energy Arc (3-Act Narrative Architecture)
- **Act 1: Attention Hook (00:00 - 22.9s)**: High visual impact, establishes world & emotional stakes immediately. Keep viewer retention peak.
- **Act 2: Narrative Development & Escalation (22.9s - 91.4s)**: Deeper evidence, rapid thematic progression. **SIGNATURE HERO VISUAL BEAT** lands around **74.3s** (maximum visual spectacle/contrast).
- **Act 3: Climax & Resolution (91.4s - 114.3s)**: Emotional/intellectual payoff, decisive closing imagery, energy settles cleanly into final title/callout.

### 2. Effects Density & Pacing Map (Contrast Drives Impact)
| Time Window | Density Level | Beats / Technique |
|---|---|---|
| 00.0s - 06.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 06.0s - 12.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 12.0s - 18.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 18.0s - 24.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 24.0s - 30.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 30.0s - 36.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 36.0s - 42.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 42.0s - 48.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 48.0s - 54.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 54.0s - 60.0s | **LOW DENSITY (breathing hold)** | 0 visual beat(s) |
| 60.0s - 66.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 66.0s - 72.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 72.0s - 78.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 78.0s - 84.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 84.0s - 90.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 90.0s - 96.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 96.0s - 102.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 102.0s - 108.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 108.0s - 114.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 114.0s - 114.3s | **LOW DENSITY (breathing hold)** | 0 visual beat(s) |

### 3. Director's Motion & Transition Choreography (for `EDIT.json`)
- **Speed Ramps & Zooms**: Use `"camera": "punch_in"` or `"zoom_in"` with Remotion spring physics on key reveals.
- **Transitions**: Connect scenes with directional momentum: `"transition": "whip_left"`, `"whip_right"`, `"scale_in"`, or tactile cuts.
- **Emphasis Beats**: At most 2 rubber stamps per video; balance with `seal`, `tape`, `scrawl`, `tab`, or forensic callouts.

## Beats per line

| line | sec | beats | plan |
|---|---|---|---|
| 01 | 10.5 | 1 | asset·map or country shape |
| 02 | 3.6 | 1 | asset·document / treaty / ledger |
| 03 | 10.6 | 2 | asset·map or country shape ⟶ text |
| 04 | 6.1 | 1 | asset·document / treaty / ledger |
| 05 | 6.1 | 1 | asset·map or country shape |
| 06 | 2.0 | 1 | asset·document / treaty / ledger |
| 07 | 6.7 | 1 | asset·map or country shape |
| 08 | 5.4 | 1 | text |
| 09 | 5.3 | 1 | asset·tool or machine |
| 10 | 5.2 | 1 | asset·a pile of money / coins / goods |
| 11 | 7.7 | 1 | asset·tool or machine |
| 12 | 8.6 | 1 | reuse |
| 13 | 6.3 | 1 | asset·a person in profession dress (officer, farmer, trader) |
| 14 | 4.4 | 1 | asset·weapon (cannon, rifle) |
| 15 | 6.3 | 1 | asset·a person in profession dress (officer, farmer, trader) |
| 16 | 7.2 | 1 | text |
| 17 | 5.0 | 1 | asset·food / drink / product |
