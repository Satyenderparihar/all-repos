# Asset plan — style **noir** — 0.7 min, 8 lines

A new visual beat every **1.8 s** → **23 beats**. How they are realised:

| kind | beats | what it is |
|---|---|---|
| **scene** | 11 | full-frame generated image (wide / medium / close / detail) |
| **asset** | 7 | isolated cut-out on magenta (portrait, map, document, prop, ...) |
| reuse | 1 | camera cut / crop of an image you already have: **no new image** |
| text | 4 | title, number, counter, chart, note: **no image** |

**Images to generate: 18** (one dedicated prompt each, no two alike).
Flow time: ~0.4 min to submit at 1.3 s apart + ~2 min for the last ones to finish.

Rules for SHOTS.json: every image shot needs `line`, `cue` (a word spoken in that line), `archetype`, and for scenes `size`. Run `python studio.py lint` before `prompts`: it rejects duplicates and weak variety.

## 🎬 Claude Video Director Blueprint (Universal Production Engine)

### 1. Energy Arc (3-Act Narrative Architecture)
- **Act 1: Attention Hook (00:00 - 8.1s)**: High visual impact, establishes world & emotional stakes immediately. Keep viewer retention peak.
- **Act 2: Narrative Development & Escalation (8.1s - 32.5s)**: Deeper evidence, rapid thematic progression. **SIGNATURE HERO VISUAL BEAT** lands around **26.4s** (maximum visual spectacle/contrast).
- **Act 3: Climax & Resolution (32.5s - 40.6s)**: Emotional/intellectual payoff, decisive closing imagery, energy settles cleanly into final title/callout.

### 2. Effects Density & Pacing Map (Contrast Drives Impact)
| Time Window | Density Level | Beats / Technique |
|---|---|---|
| 00.0s - 06.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 06.0s - 12.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 12.0s - 18.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 18.0s - 24.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 24.0s - 30.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 30.0s - 36.0s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |
| 36.0s - 40.6s | **MEDIUM DENSITY (steady narrative)** | 3 visual beat(s) |

### 3. Director's Motion & Transition Choreography (for `EDIT.json`)
- **Speed Ramps & Zooms**: Use `"camera": "punch_in"` or `"zoom_in"` with Remotion spring physics on key reveals.
- **Transitions**: Connect scenes with directional momentum: `"transition": "whip_left"`, `"whip_right"`, `"scale_in"`, or tactile cuts.
- **Emphasis Beats**: At most 2 rubber stamps per video; balance with `seal`, `tape`, `scrawl`, `tab`, or forensic callouts.

## Beats per line

| line | sec | beats | plan |
|---|---|---|---|
| 1 | 3.7 | 2 | scene·wide·wide establishing shot of the location at night ⟶ asset·evidence photograph (polaroid portrait) |
| 2 | 6.6 | 4 | scene·medium·medium shot of the key person in shadow ⟶ text ⟶ asset·clock / calendar page ⟶ scene·close·extreme close-up of eyes / hands / a detail |
| 3 | 3.5 | 2 | scene·detail·over-the-shoulder looking at evidence ⟶ text |
| 4 | 5.4 | 3 | scene·medium·high-angle surveillance view ⟶ reuse ⟶ asset·weapon / tool |
| 5 | 5.0 | 3 | scene·close·low-angle looming figure ⟶ asset·personal item (watch, ring, shoe) ⟶ text |
| 6 | 4.9 | 3 | scene·wide·silhouette against a light source ⟶ text ⟶ asset·weapon / tool |
| 7 | 4.6 | 3 | scene·detail·empty room after the event ⟶ asset·personal item (watch, ring, shoe) ⟶ scene·wide·reflection in glass / water / metal |
| 8 | 3.9 | 3 | scene·medium·through a keyhole / doorway / window ⟶ asset·weapon / tool ⟶ scene·close·wide establishing shot of the location at night |
