> v4: the old yellow-outline + red/green sticker look is retired. Use `modern-text-styles.md` (box / behind / badge) and the user's reference images. The text-job and scoring steps below still apply.

# Thumbnail text mastery (what to write, how to style it, how to prove it is the best line)

The image gets the click; the text decides whether the click makes sense. Run this on EVERY variant. Evidence behind the numbers is in `research-2026-findings.md`; formulas and style choices below are design reasoning, so A/B them.

## Facts that shape the rules

- In 500 breakout videos (vidIQ 2026): 28% had no text, 52% had 3 words or fewer, median 5 words among those with text. In 1M+ view videos, 46% of thumbnail text was fully complementary to the title and 4% repeated it exactly (OverseerOS). Text is optional, never filler.
- Therefore: default 1-3 words, max 4 (up to 7 only if it is ONE clear message that still reads at feed size). If the image already says it, use no text and test it against a text version.

## Step 0: choose the JOB of the text (one job only)

| Job | What the text does | Example |
| --- | --- | --- |
| Stake | Shows what is at risk or won | `-Rs 8,400`, `1 LAKH` |
| Time / count | Makes the effort visible | `DAY 47`, `100 DIN`, `24 GHANTE` |
| Open question | Raises what the image cannot answer | `KYA MILA?`, `SACH YA JHOOTH?` |
| Reaction / voice | The subject's thought, like a speech bubble | `ARRE YE KYA?`, `MAINE KYA KIYA` |
| Warning / mistake | Names the trap | `GALTI`, `MAT KARO`, `STOP` |
| Proof label | Tags a real artifact | `REAL RESULT`, `ASLI`, `YE CANDLE` |
| Twist / rule | A weird constraint | `BINA STOP LOSS`, `SIRF 1 RULE` |

If you cannot name the job in one word, the line is decoration: delete it.

## 12 laws of a best line

1. **Add, never repeat.** Title says what; text adds stake, proof, time or voice. (`textcraft.py score ... --title` flags repeats.)
2. **Concrete beats abstract.** A number, amount, time frame or named object beats an adjective. `Rs 1 LAKH` > `HUGE LOSS`.
3. **Spoken, not written.** Say it out loud as a friend would: `FAS GAYA`, not `FINANCIAL DIFFICULTY`.
4. **Verb or feeling in it.** `GAYA`, `KHATAM`, `FAIL`, `QUIT` carry motion; labels are flat.
5. **Open one loop only.** One question or contrast (`vs`, `?`, `->`), never two.
6. **Front-load the hook word.** The most important word first and in the hero color.
7. **Three words is the ceiling for a hero line.** Cut every word that does not change the meaning.
8. **No hype adjectives** (amazing, insane, best, ultimate, secret). Replace with a number or a feeling.
9. **No guarantee words** (sure shot, 100%, pakka, risk-free, daily profit). They are false, a trust risk and a policy risk.
10. **Make it true on screen in 30 seconds.** If the video cannot show it, do not write it.
11. **Match the face.** Dread text with a smirk reads as a mismatch; a calm face + `-1 LAKH` reads as story.
12. **Make the text and image disagree slightly.** The image shows the calm moment, the text names the cost (or the image shows chaos, the text is a quiet number). The gap is the curiosity.

## Formula library (fill the blanks with REAL numbers; examples in Hinglish and English)

| # | Formula | Hinglish | English |
| --- | --- | --- | --- |
| 1 | Number alone | `100 DIN` | `100 DAYS` |
| 2 | Number + thing | `Rs 5000 ME` | `ONLY $50` |
| 3 | Loss/gain verb | `1 LAKH GAYA` | `LOST $1,200` |
| 4 | Time stamp | `DAY 47`, `3 SEC BAAD` | `DAY 47`, `0:03 LEFT` |
| 5 | Versus | `Rs 1 vs Rs 1 LAKH` | `$1 vs $1,000` |
| 6 | Before > after | `PEHLE > BAAD` | `DAY 1 > DAY 90` |
| 7 | One-word question | `KYA?`, `KAUN?` | `WHY?`, `REAL?` |
| 8 | Either/or | `SACH YA JHOOTH?` | `REAL OR FAKE?` |
| 9 | Caught/trapped | `FAS GAYA`, `PAKDA GAYA` | `TRAPPED`, `BUSTED` |
| 10 | Mistake | `GALTI`, `AISE NAHI` | `WRONG WAY`, `DON'T` |
| 11 | Rule twist | `BINA INDICATOR`, `SIRF 1 CANDLE` | `NO INDICATORS`, `1 RULE` |
| 12 | Proof label | `ASLI RESULT`, `YE DEKHO` | `REAL RESULT`, `LOOK` |
| 13 | Hidden answer | `AAGE KYA?`, `KYA NIKLA?` | `WHAT'S INSIDE?` |
| 14 | Voice bubble | `YE KYA HUA?`, `PAPA NE DEKHA` | `WAIT, WHAT?` |
| 15 | Level / rank | `LEVEL 100`, `#1` | `LEVEL 100`, `RANK 1` |
| 16 | Percent | `90% FAIL`, `3% BACHE` | `90% FAIL` (only with a real source) |
| 17 | Place + stake | `MUMBAI ME Rs 500` | `$20 IN TOKYO` |
| 18 | Last chance | `LAST 10 SEC`, `AAKHRI` | `LAST CHANCE` |

Always generate 10-12 candidates across at least 5 formulas, score them, keep the top 3.

## Process (do silently; show only the winner + 2 alternates)

1. Pick the text job and the hero word.
2. `python3 scripts/textcraft.py suggest --number "..." --subject "..." --lang hinglish --title "<title>"` for templates, then add your own lines from the formulas.
3. `python3 scripts/textcraft.py score "A" "B" "C" ... --title "<title>"`. Keep lines at 9+ (BEST) or fix to 8+ with one specific change.
4. Pick style + position (below). Render the top 2-3 on the real art: `python3 scripts/text_variants.py art.png --texts "A" "B" "C" --styles classic bar sticker -o text_sheet.png`. Judge the `_phone.png` sheet: which still reads in one second?
5. Final: `python3 scripts/thumbnail.py art.png out.png --text "..." --hero-word WORD --style ... --position ... --preview`.
6. A/B plan: text vs no text first, then line A vs line B (one variable at a time).

## Typography spec (1280x720)

| Item | Spec |
| --- | --- |
| Fonts | v4 modern default: Poppins Bold (Latin, Devanagari, rupee sign) with soft shadow, NO thick outline. Look: `modern-text-styles.md`. Legacy only on request: Anton, Bebas Neue, Mukta ExtraBold, Hind Bold (all bundled) |
| Size | Hero line cap height at least 12% of the height (about 90 px); default font size 18% of height (130 px); numbers at least 80 px tall |
| Lines | 1 line preferred; 2 lines max, balanced; never 3 |
| Colors | Max 2 text colors: base (white or yellow) + hero (the number or key word). Never rainbow |
| Stroke | Classic style: thick black stroke (size/11) + soft shadow. Stroke must not choke counters (holes of 8, 6, 9 and Devanagari matras) |
| Contrast | Text must separate from the background at 168x94 px: dark stroke on bright art, light on dark. If not, switch style to bar or sticker |
| Case | English ALL CAPS; Hindi has no case, so use bolder weight and a little larger size (the script adds line height for matras) |
| Placement | Opposite the face: face left, text right (or the reverse). Never on the face, never bottom-right (the script nudges it away), keep 3-4% margin from the edge |
| Shorts | Keep text in the middle band (3:2 crop) |

## Style chooser

| Style (`--style`) | Use when | Why |
| --- | --- | --- |
| `classic` | Clean or dark background, high-energy channels | Fast read, the MrBeast look; add `--hero-word` for the number |
| `bar` | Busy or bright photo where stroke text gets lost | The bar gives guaranteed contrast; looks like a news/label tag |
| `sticker` | Evidence, documents, human feel; a niche full of glow text | Reads like a real label stuck on the photo (`--rotate -3`); breaks the AI-glossy look |

Rotation: 0 for serious/finance, -3 to -5 for playful or sticker. Never rotate more than 6 degrees.

## Script rules (Hinglish)

- One script per thumbnail: Roman Hinglish (`FAS GAYA`) or Devanagari (`फँस गया`), never mixed in one line. `textcraft.py` flags a mix.
- Numbers in Indian style: `Rs 1,00,000`, `1 LAKH`, `10 CR`. Consistent spelling across videos.
- No emoji in text (fonts do not render them); draw an icon on the art instead.
- Devanagari at the same size looks lighter than caps: go about 10% larger and use ExtraBold.

## Text bank for trading / finance (Hinglish, only if TRUE in the video)

`-1 LAKH`, `Rs 8,400 GAYA`, `SIRF 1 CANDLE`, `BINA INDICATOR`, `STOP LOSS KA SACH`, `90% FAIL KYUN?`, `YE CANDLE`, `ENTRY GALAT?`, `PEHLE vs BAAD`, `30 DIN RESULT`, `LIVE TRADE`, `LOSS DIKHAYA`, `ASLI P&L`, `FREE INDICATOR`, `COPY-PASTE`, `10 SEC ME`, `BUY ya SELL?`, `FAKE BREAKOUT`, `TRAP!`, `SL HIT`.
Never: `SURE SHOT`, `100% ACCURATE`, `DAILY PROFIT`, `PAKKA PAISA`, `LOSS NAHI`, any guaranteed return.

## Common failures

| Failure | Fix |
| --- | --- |
| Text repeats the title | Replace with stake, proof or voice |
| 5+ words, sentence | Cut to the one hook word + number |
| Hype adjective | Swap for number or feeling |
| Text over the face or bottom-right | Move opposite the face; the script avoids the badge |
| Two colors fighting (red on red) | One base + one hero, contrast checked at phone size |
| Looks pasted | Match light/shadow; try sticker or bar style; add slight grain over everything |
| Unreadable at 168x94 | Fewer words, larger size, switch to bar |

## Reply addition (per variant, one line)

`Text: MAIN | alt 1 | alt 2 -> style classic/bar/sticker, hero word X, position, text score 9.2/10`
