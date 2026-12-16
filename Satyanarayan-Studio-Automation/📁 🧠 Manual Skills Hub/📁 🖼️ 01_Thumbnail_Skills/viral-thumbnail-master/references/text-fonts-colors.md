# Thumbnail text, fonts and colors (quick spec)

For choosing WHAT to write and how to style it (jobs, formulas, scoring, styles) read `thumbnail-text-mastery.md` first. Tools: `scripts/textcraft.py` (score and suggest lines), `scripts/text_variants.py` (compare options and styles at phone size), `scripts/thumbnail.py --style classic|bar|sticker --hero-word WORD`.

Bundled free fonts (SIL Open Font License) live in `scripts/fonts/`:
- `anton_Anton-Regular.ttf`: heavy condensed English caps, the classic MrBeast-style look.
- `bebasneue_BebasNeue-Regular.ttf`: lighter condensed caps for cleaner or tech looks.
- `mukta_Mukta-ExtraBold.ttf` and `hind_Hind-Bold.ttf`: bold Devanagari, for Hindi text. `scripts/thumbnail.py` switches to Mukta automatically when the text contains Hindi letters.

Usage:
```
python3 scripts/thumbnail.py art.png out.png --text "100 DAYS" --preview
python3 scripts/thumbnail.py art.png out.png --text "फँस गया" --position top --preview
```
Hindi and Hinglish text: Devanagari is the better choice when the audience reads Hindi; Roman Hinglish ("FAS GAYA") reads faster for mixed audiences. Test both if unsure.

## Text rules

- 0-4 words, huge, 1 line when possible. Never on the face, never in the bottom-right corner.
- Fill: white or yellow. Outline: thick black. Add a soft shadow for separation on busy backgrounds.
- Max 2 text colors. Put the most important word (number, price, DAY) in the hero color.
- Do not repeat the title; add the stake, the number, or the twist.
- Always check the phone preview (`--preview`): if it is not readable at feed size, shorten the text.

## Safe color pairs (high contrast)

| Mood | Pair |
| --- | --- |
| Money, win | green + gold on dark |
| Danger, challenge | red + yellow on dark or real scene |
| Tech, calm | blue + white or orange accent |
| Gaming | purple + cyan neon |
| Hype, kids | primary red, yellow, blue |
| News, urgent | red + white on black |
