# Asset plan — style **doodle** — 1.8 min, 15 lines

A new visual beat every **2.2 s** → **48 beats**. How they are realised:

| kind | beats | what it is |
|---|---|---|
| **scene** | 0 | full-frame generated image (wide / medium / close / detail) |
| **asset** | 36 | isolated cut-out on magenta (portrait, map, document, prop, ...) |
| reuse | 3 | camera cut / crop of an image you already have: **no new image** |
| text | 9 | title, number, counter, chart, note: **no image** |

**Images to generate: 36** (one dedicated prompt each, no two alike).
Flow time: ~0.8 min to submit at 1.3 s apart + ~2 min for the last ones to finish.

Rules for SHOTS.json: every image shot needs `line`, `cue` (a word spoken in that line), `archetype`, and for scenes `size`. Run `python studio.py lint` before `prompts`: it rejects duplicates and weak variety.

## 🎬 Claude Video Director Blueprint (Universal Production Engine)

### 1. Energy Arc (3-Act Narrative Architecture)
- **Act 1: Attention Hook (00:00 - 21.4s)**: High visual impact, establishes world & emotional stakes immediately. Keep viewer retention peak.
- **Act 2: Narrative Development & Escalation (21.4s - 85.7s)**: Deeper evidence, rapid thematic progression. **SIGNATURE HERO VISUAL BEAT** lands around **69.7s** (maximum visual spectacle/contrast).
- **Act 3: Climax & Resolution (85.7s - 107.2s)**: Emotional/intellectual payoff, decisive closing imagery, energy settles cleanly into final title/callout.

### 2. Effects Density & Pacing Map (Contrast Drives Impact)
| Time Window | Density Level | Beats / Technique |
|---|---|---|
| 00.0s - 06.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 06.0s - 12.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 12.0s - 18.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 18.0s - 24.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 24.0s - 30.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 30.0s - 36.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 36.0s - 42.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 42.0s - 48.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 48.0s - 54.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 54.0s - 60.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 60.0s - 66.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 66.0s - 72.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 72.0s - 78.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 78.0s - 84.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 84.0s - 90.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 90.0s - 96.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 96.0s - 102.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 102.0s - 107.2s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |

### 3. Director's Motion & Transition Choreography (for `EDIT.json`)
- **Speed Ramps & Zooms**: Use `"camera": "punch_in"` or `"zoom_in"` with Remotion spring physics on key reveals.
- **Transitions**: Connect scenes with directional momentum: `"transition": "whip_left"`, `"whip_right"`, `"scale_in"`, or tactile cuts.
- **Emphasis Beats**: At most 2 rubber stamps per video; balance with `seal`, `tape`, `scrawl`, `tab`, or forensic callouts.

## Beats per line

| line | sec | beats | plan |
|---|---|---|---|
| 01 | 4.4 | 2 | asset·map or country shape ⟶ asset·building / fort / factory |
| 02 | 6.3 | 3 | asset·symbol / flag ⟶ text ⟶ asset·ship / train / vehicle |
| 03 | 8.4 | 4 | asset·animal ⟶ asset·plant or crop ⟶ asset·weapon (cannon, rifle) ⟶ text |
| 04 | 3.2 | 2 | asset·a person in profession dress (officer, farmer, trader) ⟶ asset·tool or machine |
| 05 | 5.6 | 3 | asset·a pile of money / coins / goods ⟶ reuse ⟶ asset·document / treaty / ledger |
| 06 | 7.8 | 4 | asset·map or country shape ⟶ asset·building / fort / factory ⟶ text ⟶ asset·animal |
| 07 | 5.2 | 2 | asset·ship / train / vehicle ⟶ text |
| 08 | 8.4 | 4 | asset·animal ⟶ text ⟶ asset·plant or crop ⟶ asset·weapon (cannon, rifle) |
| 09 | 7.8 | 4 | asset·a person in profession dress (officer, farmer, trader) ⟶ asset·tool or machine ⟶ reuse ⟶ text |
| 10 | 8.1 | 4 | asset·a pile of money / coins / goods ⟶ asset·document / treaty / ledger ⟶ asset·symbol / flag ⟶ text |
| 11 | 7.5 | 4 | asset·building / fort / factory ⟶ asset·animal ⟶ asset·plant or crop ⟶ asset·weapon (cannon, rifle) |
| 12 | 8.7 | 4 | text ⟶ asset·a person in profession dress (officer, farmer, trader) ⟶ asset·tool or machine ⟶ asset·map or country shape |
| 13 | 6.5 | 3 | asset·document / treaty / ledger ⟶ text ⟶ asset·symbol / flag |
| 14 | 4.4 | 2 | asset·building / fort / factory ⟶ asset·animal |
| 15 | 7.2 | 3 | asset·ship / train / vehicle ⟶ reuse ⟶ asset·food / drink / product |
