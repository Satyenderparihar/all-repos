# Asset plan — style **noir** — 1.5 min, 15 lines

A new visual beat every **1.8 s** → **51 beats**. How they are realised:

| kind | beats | what it is |
|---|---|---|
| **scene** | 24 | full-frame generated image (wide / medium / close / detail) |
| **asset** | 16 | isolated cut-out on magenta (portrait, map, document, prop, ...) |
| reuse | 3 | camera cut / crop of an image you already have: **no new image** |
| text | 8 | title, number, counter, chart, note: **no image** |

**Images to generate: 40** (one dedicated prompt each, no two alike).
Flow time: ~0.9 min to submit at 1.3 s apart + ~2 min for the last ones to finish.

Rules for SHOTS.json: every image shot needs `line`, `cue` (a word spoken in that line), `archetype`, and for scenes `size`. Run `python studio.py lint` before `prompts`: it rejects duplicates and weak variety.

## 🎬 Claude Video Director Blueprint (Universal Production Engine)

### 1. Energy Arc (3-Act Narrative Architecture)
- **Act 1: Attention Hook (00:00 - 18.2s)**: High visual impact, establishes world & emotional stakes immediately. Keep viewer retention peak.
- **Act 2: Narrative Development & Escalation (18.2s - 72.8s)**: Deeper evidence, rapid thematic progression. **SIGNATURE HERO VISUAL BEAT** lands around **59.2s** (maximum visual spectacle/contrast).
- **Act 3: Climax & Resolution (72.8s - 91.0s)**: Emotional/intellectual payoff, decisive closing imagery, energy settles cleanly into final title/callout.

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
| 42.0s - 48.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 48.0s - 54.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 54.0s - 60.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 60.0s - 66.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 66.0s - 72.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 72.0s - 78.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 78.0s - 84.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 84.0s - 90.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 90.0s - 91.0s | **LOW DENSITY (breathing hold)** | 1 visual beat(s) |

### 3. Director's Motion & Transition Choreography (for `EDIT.json`)
- **Speed Ramps & Zooms**: Use `"camera": "punch_in"` or `"zoom_in"` with Remotion spring physics on key reveals.
- **Transitions**: Connect scenes with directional momentum: `"transition": "whip_left"`, `"whip_right"`, `"scale_in"`, or tactile cuts.
- **Emphasis Beats**: At most 2 rubber stamps per video; balance with `seal`, `tape`, `scrawl`, `tab`, or forensic callouts.

## Beats per line

| line | sec | beats | plan |
|---|---|---|---|
| 01 | 4.0 | 2 | scene·wide·wide establishing shot of the location at night ⟶ text |
| 02 | 4.5 | 3 | scene·medium·medium shot of the key person in shadow ⟶ text ⟶ asset·weapon / tool |
| 03 | 4.3 | 2 | scene·close·extreme close-up of eyes / hands / a detail ⟶ scene·detail·over-the-shoulder looking at evidence |
| 04 | 5.4 | 3 | asset·recording device (tape, radio, camera) ⟶ scene·medium·high-angle surveillance view ⟶ reuse |
| 05 | 8.1 | 5 | asset·document / letter / report page ⟶ scene·close·low-angle looming figure ⟶ asset·personal item (watch, ring, shoe) ⟶ scene·wide·silhouette against a light source ⟶ scene·detail·empty room after the event |
| 06 | 6.2 | 4 | text ⟶ asset·weapon / tool ⟶ scene·wide·reflection in glass / water / metal ⟶ asset·clock / calendar page |
| 07 | 6.6 | 4 | scene·medium·through a keyhole / doorway / window ⟶ scene·close·wide establishing shot of the location at night ⟶ asset·evidence photograph (polaroid portrait) ⟶ scene·detail·medium shot of the key person in shadow |
| 08 | 6.1 | 4 | text ⟶ asset·clock / calendar page ⟶ scene·medium·extreme close-up of eyes / hands / a detail ⟶ scene·close·over-the-shoulder looking at evidence |
| 09 | 6.0 | 4 | asset·evidence photograph (polaroid portrait) ⟶ scene·wide·high-angle surveillance view ⟶ reuse ⟶ text |
| 10 | 6.0 | 4 | scene·detail·low-angle looming figure ⟶ asset·clock / calendar page ⟶ scene·wide·silhouette against a light source ⟶ text |
| 11 | 4.8 | 3 | text ⟶ asset·evidence photograph (polaroid portrait) ⟶ scene·medium·empty room after the event |
| 12 | 6.4 | 4 | asset·clock / calendar page ⟶ scene·close·reflection in glass / water / metal ⟶ scene·detail·through a keyhole / doorway / window ⟶ asset·vehicle |
| 13 | 6.4 | 4 | scene·medium·wide establishing shot of the location at night ⟶ text ⟶ asset·key / lock / seal ⟶ scene·close·medium shot of the key person in shadow |
| 14 | 3.6 | 2 | scene·wide·extreme close-up of eyes / hands / a detail ⟶ asset·vehicle |
| 15 | 4.6 | 3 | scene·detail·over-the-shoulder looking at evidence ⟶ reuse ⟶ asset·key / lock / seal |
