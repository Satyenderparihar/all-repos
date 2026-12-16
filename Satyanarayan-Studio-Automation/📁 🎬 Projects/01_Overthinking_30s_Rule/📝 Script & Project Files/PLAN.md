# Asset plan — style **box** — 1.6 min, 16 lines

A new visual beat every **3.0 s** → **33 beats**. How they are realised:

| kind | beats | what it is |
|---|---|---|
| **scene** | 7 | full-frame generated image (wide / medium / close / detail) |
| **asset** | 9 | isolated cut-out on magenta (portrait, map, document, prop, ...) |
| reuse | 2 | camera cut / crop of an image you already have: **no new image** |
| text | 15 | title, number, counter, chart, note: **no image** |

**Images to generate: 16** (one dedicated prompt each, no two alike).
Flow time: ~0.3 min to submit at 1.3 s apart + ~2 min for the last ones to finish.

Rules for SHOTS.json: every image shot needs `line`, `cue` (a word spoken in that line), `archetype`, and for scenes `size`. Run `python studio.py lint` before `prompts`: it rejects duplicates and weak variety.

## 🎬 Claude Video Director Blueprint (Universal Production Engine)

### 1. Energy Arc (3-Act Narrative Architecture)
- **Act 1: Attention Hook (00:00 - 19.8s)**: High visual impact, establishes world & emotional stakes immediately. Keep viewer retention peak.
- **Act 2: Narrative Development & Escalation (19.8s - 79.0s)**: Deeper evidence, rapid thematic progression. **SIGNATURE HERO VISUAL BEAT** lands around **64.2s** (maximum visual spectacle/contrast).
- **Act 3: Climax & Resolution (79.0s - 98.8s)**: Emotional/intellectual payoff, decisive closing imagery, energy settles cleanly into final title/callout.

### 2. Effects Density & Pacing Map (Contrast Drives Impact)
| Time Window | Density Level | Beats / Technique |
|---|---|---|
| 00.0s - 06.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 06.0s - 12.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 12.0s - 18.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 18.0s - 24.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 24.0s - 30.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 30.0s - 36.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 36.0s - 42.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 42.0s - 48.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 48.0s - 54.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 54.0s - 60.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 60.0s - 66.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 66.0s - 72.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 72.0s - 78.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 78.0s - 84.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 84.0s - 90.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 90.0s - 96.0s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |
| 96.0s - 98.8s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |

### 3. Director's Motion & Transition Choreography (for `EDIT.json`)
- **Speed Ramps & Zooms**: Use `"camera": "punch_in"` or `"zoom_in"` with Remotion spring physics on key reveals.
- **Transitions**: Connect scenes with directional momentum: `"transition": "whip_left"`, `"whip_right"`, `"scale_in"`, or tactile cuts.
- **Emphasis Beats**: At most 2 rubber stamps per video; balance with `seal`, `tape`, `scrawl`, `tab`, or forensic callouts.

## Beats per line

| line | sec | beats | plan |
|---|---|---|---|
| 01 | 7.0 | 3 | text ⟶ asset·product on graphite ⟶ scene·wide·premium environment photograph |
| 02 | 8.7 | 3 | text ⟶ reuse ⟶ text |
| 03 | 3.2 | 1 | asset·packaging / package |
| 04 | 8.7 | 3 | scene·medium·close-up of a material / texture ⟶ text ⟶ asset·chart-friendly symbol |
| 05 | 3.7 | 1 | text |
| 06 | 6.3 | 2 | scene·close·workspace overhead ⟶ text |
| 07 | 2.8 | 1 | asset·chart-friendly symbol |
| 08 | 7.9 | 3 | text ⟶ scene·detail·skyline / location ⟶ text |
| 09 | 7.2 | 3 | asset·icon-like object ⟶ text ⟶ reuse |
| 10 | 5.1 | 2 | scene·medium·abstract light-and-shadow still life ⟶ text |
| 11 | 3.5 | 1 | asset·portrait on dark backdrop |
| 12 | 6.0 | 2 | text ⟶ asset·device / gadget |
| 13 | 8.1 | 3 | scene·close·premium environment photograph ⟶ text ⟶ text |
| 14 | 3.7 | 1 | asset·product on graphite |
| 15 | 5.1 | 2 | scene·wide·close-up of a material / texture ⟶ text |
| 16 | 4.5 | 2 | text ⟶ asset·packaging / package |
