# Worked examples (Hinglish) - idea shapes

v3 note: the AI prompts below are older and longer. Show prompts in the SIMPLE 40-60 word format and add the Viral Chance line, see `simple-prompt-and-viral-score.md` section 4.

Own examples written to show the expected output. They are illustrations, not tested results. Each uses the 3-variant format, one different archetype per variant, Four Cs score, and a lint note.

---

## Example 1: Gaming - "Minecraft me 100 din survive kiya"

Assumptions: Minecraft survival channel, creator face photo provided, 16:9.

### Variant 1: Number + danger
- **Title:** I Survived 100 Days In Hardcore Minecraft
- **Hook:** the number is the story, the danger shows the stakes.
- **Thumbnail text:** DAY 100
- **Composition:** Subject: face on the left third, eyes wide, tired but alive. Stakes object: a lava-lit cave and a creeper behind. Background: dark cave, orange glow.
- **Color:** orange + black, cyan rim light.
- **AI prompt:** "The first image is the creator; keep the exact face. Chest-up on the left third, wide eyes, relieved shocked expression. Behind: a dark Minecraft cave with glowing orange lava and a green creeper. Strong rim light, saturated, photoreal blend, 16:9, no text, bottom-right empty."
- **Four Cs:** Composition 9, Color 9, Clean assets 8, Curiosity 8.

### Variant 2: Before / after
- **Title:** Day 1 vs Day 100 In Minecraft
- **Text:** 1 > 100
- **Composition:** hard vertical split; left: tiny dirt hut, dull; right: huge glowing base, vivid; face centered low, same expression both sides.
- **Color:** desaturated brown left, gold + blue right.

### Variant 3: Hidden answer
- **Title:** The Last Thing I Found Was Insane (use a number or name if true)
- **Text:** KYA MILA?
- **Composition:** face with shocked look, a chest glowing but the contents blurred, arrow sparingly.

**Test first:** Variant 1. **A/B next:** face vs no face.
**Lint:** `python3 scripts/title.py --title "I Survived 100 Days In Hardcore Minecraft" --thumb "DAY 100"`

---

## Example 2: Finance - "Share market me 1 lakh ka nuksaan"

### Variant 1: Danger / money
- **Title:** I Lost Rs 1,00,000 In 30 Days
- **Text:** -1 LAKH
- **Composition:** serious shocked face right third, giant red falling chart arrow behind, phone showing red numbers.
- **Color:** red + white on black.
- Honesty rule: only use if the video really shows this loss.

### Variant 2: Versus
- **Title:** Rs 10,000 SIP vs Rs 10,000 Trading
- **Text:** KAUN JEETA?
- **Composition:** split cool blue vs warm orange, VS badge, equal scale.

### Variant 3: Open question
- **Title:** Why 90% Traders Lose Money
- **Text:** SACH
- **Composition:** face with raised eyebrow, a covered paper marked with a percent, dark bg.

---

## Example 3: Vlog / travel - "Manali me 3 din Rs 5000 me"

### Variant 1: Budget stake
- **Title:** 3 Days In Manali With Only Rs 5000
- **Text:** Rs 5000
- **Composition:** candid smile on left third, snowy mountain large, golden-hour light, small cash notes in hand.

### Variant 2: Story moment
- **Title:** We Got Stuck In Snow In Manali
- **Text:** FAS GAYE
- **Composition:** low-angle car half buried in snow, worried face, diagonal road.

### Variant 3: Before / after budget
- **Title:** Rs 5000 vs Rs 50,000 Manali Trip
- **Text:** KAUN BEHTAR?
- **Composition:** split: cheap hostel vs luxury hotel view, same person both halves.
