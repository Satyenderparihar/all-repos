# Asset plan — style **sticker** — 1.7 min, 16 lines

A new visual beat every **4.5 s** → **23 beats**. How they are realised:

| kind | beats | what it is |
|---|---|---|
| **scene** | 0 | full-frame generated image (wide / medium / close / detail) |
| **asset** | 17 | isolated cut-out on magenta (portrait, map, document, prop, ...) |
| reuse | 1 | camera cut / crop of an image you already have: **no new image** |
| text | 5 | title, number, counter, chart, note: **no image** |

**Images to generate: 17** (one dedicated prompt each, no two alike).
Flow time: ~0.4 min to submit at 1.3 s apart + ~2 min for the last ones to finish.

Rules for SHOTS.json: every image shot needs `line`, `cue` (a word spoken in that line), `archetype`, and for scenes `size`. Run `python studio.py lint` before `prompts`: it rejects duplicates and weak variety.

## 🎬 Claude Video Director Blueprint (Universal Production Engine)

### 1. Energy Arc (3-Act Narrative Architecture)
- **Act 1: Attention Hook (00:00 - 20.3s)**: High visual impact, establishes world & emotional stakes immediately. Keep viewer retention peak.
- **Act 2: Narrative Development & Escalation (20.3s - 81.3s)**: Deeper evidence, rapid thematic progression. **SIGNATURE HERO VISUAL BEAT** lands around **66.1s** (maximum visual spectacle/contrast).
- **Act 3: Climax & Resolution (81.3s - 101.7s)**: Emotional/intellectual payoff, decisive closing imagery, energy settles cleanly into final title/callout.

### 2. Effects Density & Pacing Map (Contrast Drives Impact)
| Time Window | Density Level | Beats / Technique |
|---|---|---|
| 00.0s - 06.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 06.0s - 12.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 12.0s - 18.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 18.0s - 24.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 24.0s - 30.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 30.0s - 36.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 36.0s - 42.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 42.0s - 48.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 48.0s - 54.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 54.0s - 60.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 60.0s - 66.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 66.0s - 72.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 72.0s - 78.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 78.0s - 84.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 84.0s - 90.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |
| 90.0s - 96.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 96.0s - 101.7s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |

### 3. Director's Motion & Transition Choreography (for `EDIT.json`)
- **Speed Ramps & Zooms**: Use `"camera": "punch_in"` or `"zoom_in"` with Remotion spring physics on key reveals.
- **Transitions**: Connect scenes with directional momentum: `"transition": "whip_left"`, `"whip_right"`, `"scale_in"`, or tactile cuts.
- **Emphasis Beats**: At most 2 rubber stamps per video; balance with `seal`, `tape`, `scrawl`, `tab`, or forensic callouts.

## Beats per line

| line | sec | beats | plan |
|---|---|---|---|
| 01 | 5.4 | 1 | asset·map or country shape |
| 02 | 4.0 | 1 | asset·document / treaty / ledger |
| 03 | 8.0 | 2 | asset·map or country shape ⟶ text |
| 04 | 8.9 | 2 | asset·document / treaty / ledger ⟶ asset·symbol / flag |
| 05 | 8.6 | 2 | asset·building / fort / factory ⟶ asset·animal |
| 06 | 3.5 | 1 | text |
| 07 | 7.1 | 2 | asset·building / fort / factory ⟶ asset·animal |
| 08 | 4.1 | 1 | asset·ship / train / vehicle |
| 09 | 4.5 | 1 | reuse |
| 10 | 5.2 | 1 | asset·symbol / flag |
| 11 | 7.2 | 2 | asset·building / fort / factory ⟶ asset·animal |
| 12 | 3.9 | 1 | text |
| 13 | 4.6 | 1 | asset·building / fort / factory |
| 14 | 5.1 | 1 | asset·symbol / flag |
| 15 | 7.0 | 2 | asset·building / fort / factory ⟶ text |
| 16 | 6.3 | 2 | text ⟶ asset·symbol / flag |
