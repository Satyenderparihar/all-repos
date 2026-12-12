# Asset plan — style **scam** — 1.7 min, 16 lines

A new visual beat every **1.4 s** → **71 beats**. How they are realised:

| kind | beats | what it is |
|---|---|---|
| **scene** | 33 | full-frame generated image (wide / medium / close / detail) |
| **asset** | 28 | isolated cut-out on magenta (portrait, map, document, prop, ...) |
| reuse | 4 | camera cut / crop of an image you already have: **no new image** |
| text | 6 | title, number, counter, chart, note: **no image** |

**Images to generate: 61** (one dedicated prompt each, no two alike).
Flow time: ~1.3 min to submit at 1.3 s apart + ~2 min for the last ones to finish.

Rules for SHOTS.json: every image shot needs `line`, `cue` (a word spoken in that line), `archetype`, and for scenes `size`. Run `python studio.py lint` before `prompts`: it rejects duplicates and weak variety.

## 🎬 Claude Video Director Blueprint (Universal Production Engine)

### 1. Energy Arc (3-Act Narrative Architecture)
- **Act 1: Attention Hook (00:00 - 19.8s)**: High visual impact, establishes world & emotional stakes immediately. Keep viewer retention peak.
- **Act 2: Narrative Development & Escalation (19.8s - 79.4s)**: Deeper evidence, rapid thematic progression. **SIGNATURE HERO VISUAL BEAT** lands around **64.5s** (maximum visual spectacle/contrast).
- **Act 3: Climax & Resolution (79.4s - 99.2s)**: Emotional/intellectual payoff, decisive closing imagery, energy settles cleanly into final title/callout.

### 2. Effects Density & Pacing Map (Contrast Drives Impact)
| Time Window | Density Level | Beats / Technique |
|---|---|---|
| 00.0s - 06.0s | **HIGH DENSITY (rapid-cut energy)** | 5 visual beat(s) |
| 06.0s - 12.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 12.0s - 18.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 18.0s - 24.0s | **HIGH DENSITY (rapid-cut energy)** | 5 visual beat(s) |
| 24.0s - 30.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 30.0s - 36.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 36.0s - 42.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 42.0s - 48.0s | **HIGH DENSITY (rapid-cut energy)** | 5 visual beat(s) |
| 48.0s - 54.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 54.0s - 60.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 60.0s - 66.0s | **HIGH DENSITY (rapid-cut energy)** | 5 visual beat(s) |
| 66.0s - 72.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 72.0s - 78.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 78.0s - 84.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 84.0s - 90.0s | **HIGH DENSITY (rapid-cut energy)** | 5 visual beat(s) |
| 90.0s - 96.0s | **HIGH DENSITY (rapid-cut energy)** | 4 visual beat(s) |
| 96.0s - 99.2s | **MEDIUM DENSITY (steady narrative)** | 2 visual beat(s) |

### 3. Director's Motion & Transition Choreography (for `EDIT.json`)
- **Speed Ramps & Zooms**: Use `"camera": "punch_in"` or `"zoom_in"` with Remotion spring physics on key reveals.
- **Transitions**: Connect scenes with directional momentum: `"transition": "whip_left"`, `"whip_right"`, `"scale_in"`, or tactile cuts.
- **Emphasis Beats**: At most 2 rubber stamps per video; balance with `seal`, `tape`, `scrawl`, `tab`, or forensic callouts.

## Beats per line

| line | sec | beats | plan |
|---|---|---|---|
| 01 | 6.0 | 5 | scene·wide·dark cyber crime room with multiple glowing computer monitors showing falling red crypto charts ⟶ asset·sleek hardware cryptocurrency ledger wallet with glowing OLED display ⟶ scene·medium·investigative detective desk with leaked Discord chats, USB drives, and marked bank statements ⟶ asset·bank wire transfer confirmation paper with handwritten forensic red arrows ⟶ text |
| 02 | 6.0 | 5 | asset·bank wire transfer confirmation paper with handwritten forensic red arrows ⟶ scene·close·underground illegal call center with rows of empty headsets and glowing phishing scripts ⟶ reuse ⟶ asset·burner flip phone next to scattered anonymous prepaid SIM cards ⟶ scene·detail·glitched ATM terminal displaying zero balance error screen in dark alley |
| 03 | 7.2 | 6 | text ⟶ scene·medium·extravagant Dubai luxury penthouse with rented sports car and fake award trophies ⟶ asset·burner flip phone next to scattered anonymous prepaid SIM cards ⟶ scene·close·police cyber forensics laboratory with seized hard drives and evidence tag bags ⟶ asset·offshore company registration certificate stamped SHELL ENTITY in red ink ⟶ scene·wide·dark cyber crime room with multiple glowing computer monitors showing falling red crypto charts |
| 04 | 3.1 | 2 | asset·offshore company registration certificate stamped SHELL ENTITY in red ink ⟶ text |
| 05 | 6.2 | 5 | asset·offshore company registration certificate stamped SHELL ENTITY in red ink ⟶ scene·detail·investigative detective desk with leaked Discord chats, USB drives, and marked bank statements ⟶ scene·wide·underground illegal call center with rows of empty headsets and glowing phishing scripts ⟶ asset·counterfeit gold luxury watch with microscopic fake logo flaws ⟶ scene·medium·glitched ATM terminal displaying zero balance error screen in dark alley |
| 06 | 5.0 | 4 | asset·counterfeit gold luxury watch with microscopic fake logo flaws ⟶ scene·close·extravagant Dubai luxury penthouse with rented sports car and fake award trophies ⟶ asset·dark smartphone displaying leaked encrypted Telegram group chat with red circles ⟶ scene·detail·police cyber forensics laboratory with seized hard drives and evidence tag bags |
| 07 | 3.9 | 3 | reuse ⟶ asset·dark smartphone displaying leaked encrypted Telegram group chat with red circles ⟶ scene·medium·dark cyber crime room with multiple glowing computer monitors showing falling red crypto charts |
| 08 | 8.3 | 6 | text ⟶ scene·close·investigative detective desk with leaked Discord chats, USB drives, and marked bank statements ⟶ asset·dark smartphone displaying leaked encrypted Telegram group chat with red circles ⟶ scene·wide·underground illegal call center with rows of empty headsets and glowing phishing scripts ⟶ asset·sleek hardware cryptocurrency ledger wallet with glowing OLED display ⟶ scene·detail·glitched ATM terminal displaying zero balance error screen in dark alley |
| 09 | 4.2 | 3 | asset·sleek hardware cryptocurrency ledger wallet with glowing OLED display ⟶ scene·wide·extravagant Dubai luxury penthouse with rented sports car and fake award trophies ⟶ asset·bank wire transfer confirmation paper with handwritten forensic red arrows |
| 10 | 6.0 | 5 | scene·medium·police cyber forensics laboratory with seized hard drives and evidence tag bags ⟶ scene·close·dark cyber crime room with multiple glowing computer monitors showing falling red crypto charts ⟶ asset·bank wire transfer confirmation paper with handwritten forensic red arrows ⟶ scene·detail·investigative detective desk with leaked Discord chats, USB drives, and marked bank statements ⟶ asset·burner flip phone next to scattered anonymous prepaid SIM cards |
| 11 | 6.9 | 5 | scene·medium·underground illegal call center with rows of empty headsets and glowing phishing scripts ⟶ asset·burner flip phone next to scattered anonymous prepaid SIM cards ⟶ scene·close·glitched ATM terminal displaying zero balance error screen in dark alley ⟶ reuse ⟶ asset·offshore company registration certificate stamped SHELL ENTITY in red ink |
| 12 | 4.1 | 3 | scene·wide·extravagant Dubai luxury penthouse with rented sports car and fake award trophies ⟶ text ⟶ scene·detail·police cyber forensics laboratory with seized hard drives and evidence tag bags |
| 13 | 5.8 | 5 | asset·burner flip phone next to scattered anonymous prepaid SIM cards ⟶ scene·wide·dark cyber crime room with multiple glowing computer monitors showing falling red crypto charts ⟶ asset·offshore company registration certificate stamped SHELL ENTITY in red ink ⟶ scene·medium·investigative detective desk with leaked Discord chats, USB drives, and marked bank statements ⟶ asset·counterfeit gold luxury watch with microscopic fake logo flaws |
| 14 | 5.7 | 4 | scene·close·underground illegal call center with rows of empty headsets and glowing phishing scripts ⟶ asset·counterfeit gold luxury watch with microscopic fake logo flaws ⟶ scene·detail·glitched ATM terminal displaying zero balance error screen in dark alley ⟶ scene·medium·extravagant Dubai luxury penthouse with rented sports car and fake award trophies |
| 15 | 6.9 | 5 | asset·counterfeit gold luxury watch with microscopic fake logo flaws ⟶ scene·close·police cyber forensics laboratory with seized hard drives and evidence tag bags ⟶ asset·dark smartphone displaying leaked encrypted Telegram group chat with red circles ⟶ scene·wide·dark cyber crime room with multiple glowing computer monitors showing falling red crypto charts ⟶ asset·sleek hardware cryptocurrency ledger wallet with glowing OLED display |
| 16 | 6.3 | 5 | scene·detail·investigative detective desk with leaked Discord chats, USB drives, and marked bank statements ⟶ reuse ⟶ asset·sleek hardware cryptocurrency ledger wallet with glowing OLED display ⟶ scene·wide·underground illegal call center with rows of empty headsets and glowing phishing scripts ⟶ text |
