# Asset plan — style **sticker** — 0.7 min, 7 lines

A new visual beat every **2.5 s** → **18 beats**. How they are realised:

| kind | beats | what it is |
|---|---|---|
| **scene** | 0 | full-frame generated image (wide / medium / close / detail) |
| **asset** | 13 | isolated cut-out on magenta (portrait, map, document, prop, ...) |
| reuse | 1 | camera cut / crop of an image you already have: **no new image** |
| text | 4 | title, number, counter, chart, note: **no image** |

**Images to generate: 13** (one dedicated prompt each, no two alike).
Flow time: ~0.3 min to submit at 1.3 s apart + ~2 min for the last ones to finish.

Rules for SHOTS.json: every image shot needs `line`, `cue` (a word spoken in that line), `archetype`, and for scenes `size`. Run `python studio.py lint` before `prompts`: it rejects duplicates and weak variety.

## 🎬 Claude Video Director Blueprint (Universal Production Engine)

### 1. Energy Arc (3-Act Narrative Architecture)
- **Act 1: Attention Hook (00:00 - 8.9s)**: High visual impact, establishes world & emotional stakes immediately. Keep viewer retention peak.
- **Act 2: Narrative Development & Escalation (8.9s - 35.4s)**: Deeper evidence, rapid thematic progression. **SIGNATURE HERO VISUAL BEAT** lands around **28.8s** (maximum visual spectacle/contrast).
- **Act 3: Climax & Resolution (35.4s - 44.3s)**: Emotional/intellectual payoff, decisive closing imagery, energy settles cleanly into final title/callout.

### 2. Effects Density & Pacing Map (Contrast Drives Impact)
| Time Window | Density Level | Beats / Technique |
|---|---|---|
| 00.0s - 06.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 06.0s - 12.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 12.0s - 18.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 18.0s - 24.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 24.0s - 30.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 30.0s - 36.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 36.0s - 42.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 42.0s - 44.3s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |

### 3. Director's Motion & Transition Choreography (for `EDIT.json`)
- **Speed Ramps & Zooms**: Use `"camera": "punch_in"` or `"zoom_in"` with Remotion spring physics on key reveals.
- **Transitions**: Connect scenes with directional momentum: `"transition": "whip_left"`, `"whip_right"`, `"scale_in"`, or tactile cuts.
- **Emphasis Beats**: At most 2 rubber stamps per video; balance with `seal`, `tape`, `scrawl`, `tab`, or forensic callouts.

## Beats per line

| line | sec | beats | plan |
|---|---|---|---|
| 01 | 6.8 | 3 | asset·map or country shape ⟶ asset·building / fort / factory ⟶ text |
| 02 | 6.5 | 3 | text ⟶ asset·symbol / flag ⟶ asset·ship / train / vehicle |
| 03 | 6.3 | 3 | asset·animal ⟶ asset·plant or crop ⟶ text |
| 04 | 6.8 | 3 | asset·food / drink / product ⟶ asset·a person in profession dress (officer, farmer, trader) ⟶ asset·tool or machine |
| 05 | 4.5 | 2 | reuse ⟶ asset·a pile of money / coins / goods |
| 06 | 6.5 | 3 | asset·tool or machine ⟶ asset·map or country shape ⟶ text |
| 07 | 3.1 | 1 | asset·document / treaty / ledger |
