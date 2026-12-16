# Modern text styles (v4): the look the user wants

The user rejected the old look: thick black outline, flat yellow Anton letters, red and green sticker labels, 3 separate text pieces. NEVER output that look unless the user asks for "old style". Match the user's own reference thumbnails in `references/style-examples/` (open them with the view tool before choosing a style):

| Reference image | What to copy | CLI |
| --- | --- | --- |
| `claude-automation-free-highlight-box.jpg` | One clean line of heavy white text, the punch word (FREE, $0, SACH) inside a solid yellow rounded box with black text | `--style box --hero-word <PUNCH>` |
| `ai-video-giant-glow-plus-badge.jpg` | Giant glowing letters across the top, subject overlapping the letters, plus ONE solid yellow italic badge (AUTOMATION) | `--style behind --mask subj.png` + `--label` badge |
| `ai-dramas-giant-yellow.jpg` | Huge 2-word headline, no outline, soft shadow only, text fills a third of the frame | `--style clean --font-size` large, or `behind` |

## Rules (always)

1. Max 2 text elements: ONE headline line (1-4 words) + optionally ONE short badge (1-2 words). Never 3 pieces.
2. No thick outline, no red/green stickers, no pill with a dot unless the user likes it. Contrast comes from a soft shadow, a scrim or the highlight box.
3. One punch word gets the accent (yellow box, or gold gradient). Everything else white. Two colors total.
4. Big: headline spans about half the frame width or more, readable at 168x94 px. Smaller than the face is fine, smaller than the badge is not.
5. Headline = topic + punch, badge = the channel hook or series name (PLACEBO MONEY, AUTOMATION). Do not repeat the title.
6. Place text opposite the face, away from the bottom-right corner, never over the stake object.
7. Output 4K (3840x2160) by default, plus `--upload` for a JPG under 2 MB for YouTube.

## Commands

```
# highlight box + badge (default look)
python3 scripts/thumbnail.py art.png out.png --text "Rs 500 KA SACH" --hero-word SACH --style box --label "PLACEBO MONEY" --position top-right --upload --preview

# giant text behind the subject (make a mask first)
python3 scripts/thumbnail.py art.png out.png --text "AI DRAMAS" --style behind --mask subj_mask.png --position top

# gold gradient on the number, no box
python3 scripts/thumbnail.py art.png out.png --text "100 DIN" --hero-word 100 --style glow --position top-left
```

Styles: box, behind, clean, glow, glass, stack. `--label-style badge|pill`, `--label-pos above|below`, `--lines 1|2`. Hindi text (Devanagari) works with the same flags.

## Choosing the punch word (the "khatarnak" part)

Pick the ONE word that carries the click: FREE, $0, SACH, JHOOTH, FAIL, KAAGAZ?, 0%, LAST, BANNED, EXPOSED (only if true), a number. Formula: `[TOPIC] [PUNCH]` or `[NUMBER] = [SHOCKING WORD]?`. Generate 6 lines, show the best 3 each with its punch word. Examples that fit the style:
- `Rs 500 KA [SACH]` / `Rs 500 = [KAAGAZ?]` / `[0%] ASLI GOLD`
- `Claude Automation [FREE]` / `AI [DRAMAS]` / `SIP vs [TRADING]`

## 4K note (be honest with the user)

`thumbnail.py` writes a true 3840x2160 file with crisp text drawn at full resolution. If the AI art was generated at 1080p, the art is upscaled (sharpened, light grain) and is not new detail. For real 4K detail, download the highest resolution the app offers (2K or 4K) and pass that file in.

## Cutting the subject for `behind` (optional)

Face-aware GrabCut works on most dark or plain backgrounds: see `scripts/subject_mask.py`. Check the mask by eye; if the hair or shoulder edge is bad, use `box` instead.
