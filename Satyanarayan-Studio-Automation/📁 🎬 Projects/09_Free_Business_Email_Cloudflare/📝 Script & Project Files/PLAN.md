# Asset plan — style **noir** — 0.8 min, 9 lines

A new visual beat every **1.8 s** → **26 beats**. How they are realised:

| kind | beats | what it is |
|---|---|---|
| **scene** | 12 | full-frame generated image (wide / medium / close / detail) |
| **asset** | 9 | isolated cut-out on magenta (portrait, map, document, prop, ...) |
| reuse | 1 | camera cut / crop of an image you already have: **no new image** |
| text | 4 | title, number, counter, chart, note: **no image** |

**Images to generate: 21** (one dedicated prompt each, no two alike).
Flow time: ~0.5 min to submit at 1.3 s apart + ~2 min for the last ones to finish.

Rules for SHOTS.json: every image shot needs `line`, `cue` (a word spoken in that line), `archetype`, and for scenes `size`. Run `python studio.py lint` before `prompts`: it rejects duplicates and weak variety.

## 🎬 Claude Video Director Blueprint (Universal Production Engine)

### 1. Energy Arc (3-Act Narrative Architecture)
- **Act 1: Attention Hook (00:00 - 9.3s)**: High visual impact, establishes world & emotional stakes immediately. Keep viewer retention peak.
- **Act 2: Narrative Development & Escalation (9.3s - 37.1s)**: Deeper evidence, rapid thematic progression. **SIGNATURE HERO VISUAL BEAT** lands around **30.2s** (maximum visual spectacle/contrast).
- **Act 3: Climax & Resolution (37.1s - 46.4s)**: Emotional/intellectual payoff, decisive closing imagery, energy settles cleanly into final title/callout.

### 2. Effects Density & Pacing Map (Contrast Drives Impact)
| Time Window | Density Level | Beats / Technique |
|---|---|---|
| 00.0s - 06.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 06.0s - 12.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 12.0s - 18.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 18.0s - 24.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 24.0s - 30.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 30.0s - 36.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 36.0s - 42.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 42.0s - 46.4s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |

### 3. Director's Motion & Transition Choreography (for `EDIT.json`)
- **Speed Ramps & Zooms**: Use `"camera": "punch_in"` or `"zoom_in"` with Remotion spring physics on key reveals.
- **Transitions**: Connect scenes with directional momentum: `"transition": "whip_left"`, `"whip_right"`, `"scale_in"`, or tactile cuts.
- **Emphasis Beats**: At most 2 rubber stamps per video; balance with `seal`, `tape`, `scrawl`, `tab`, or forensic callouts.

## Beats per line

| line | sec | beats | plan |
|---|---|---|---|
| 01 | 5.4 | 3 | scene·wide·wide establishing shot of the location at night ⟶ asset·evidence photograph (polaroid portrait) ⟶ text |
| 02 | 5.4 | 3 | text ⟶ asset·clock / calendar page ⟶ scene·medium·medium shot of the key person in shadow |
| 03 | 2.9 | 2 | scene·close·extreme close-up of eyes / hands / a detail ⟶ asset·evidence photograph (polaroid portrait) |
| 04 | 5.8 | 4 | scene·detail·over-the-shoulder looking at evidence ⟶ reuse ⟶ asset·clock / calendar page ⟶ scene·medium·high-angle surveillance view |
| 05 | 6.1 | 4 | asset·evidence photograph (polaroid portrait) ⟶ scene·close·low-angle looming figure ⟶ scene·wide·silhouette against a light source ⟶ text |
| 06 | 5.4 | 3 | asset·clock / calendar page ⟶ scene·detail·empty room after the event ⟶ asset·vehicle |
| 07 | 5.2 | 3 | scene·wide·reflection in glass / water / metal ⟶ scene·medium·through a keyhole / doorway / window ⟶ asset·key / lock / seal |
| 08 | 2.7 | 2 | scene·close·wide establishing shot of the location at night ⟶ text |
| 09 | 3.2 | 2 | asset·evidence photograph (polaroid portrait) ⟶ scene·detail·medium shot of the key person in shadow |
