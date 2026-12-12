viral-thumbnail-master
Upload this zip in Claude: Settings > Capabilities > Skills > Upload skill. Do not extract it.
Then just write: "[video topic] ka thumbnail bana". Attach your photo if you have one.
Edit references/MY-CHANNEL.md once with your channel details so the skill never asks again.
All bundled sources are MIT or SIL OFL licensed, see references/SOURCES.md.

To get the real image with your own photo: open the Gemini app or Google AI Studio (Nano Banana image model), attach your photo, paste the prompt the skill gives you, then add the text with scripts/thumbnail.py or in Canva. Check current model limits and pricing in Google's own pages.

v2 upgrade (best + unique): new references unique-best-engine.md, niche-concept-bank.md, anti-ai-look-and-polish.md, india-hinglish-levers.md and a new script.
Check your finished thumbnails: python3 scripts/audit.py v1.png v2.png v3.png --competitors c1.png c2.png c3.png c4.png
(needs Pillow and numpy). It checks phone contrast, color punch, focal point, bottom-right clutter and how different each image looks from the niche and from your other variants.
v2.1: research-2026-findings.md adds checked 2026 data (what 500 breakout thumbnails share, Test & compare rules, expression evidence) with confidence tags.
v2.2: research round 2 (title vs text study, Shorts custom thumbnails, July 2026 policy, finance tips) added to research-2026-findings.md.
v2.3 text craft: references/thumbnail-text-mastery.md + scripts.
  python3 scripts/textcraft.py suggest --number "100 DIN" --subject TRADING --title "your title"
  python3 scripts/textcraft.py score "FAS GAYA" "Rs 1 LAKH GAYA" --title "your title"
  python3 scripts/text_variants.py art.png --texts "FAS GAYA" "KYA MILA?" -o text_sheet.png
  python3 scripts/thumbnail.py art.png out.png --text "Rs 1 LAKH GAYA" --hero-word LAKH --style bar --preview

v3 (simple prompt + viral chance): references/simple-prompt-and-viral-score.md + scripts/promptcheck.py
  - AI prompt is now 40-60 words, plain English, 5 slots (old long prompts = advanced mode only).
  - Every variant gets a Viral Chance score (0-10) and a 2026 trending checklist from the bundled research.
  python3 scripts/promptcheck.py "your prompt"   (checks length, filler words, 16:9, no text, bottom-right, face-lock line)

v4 (modern text + 4K): references/modern-text-styles.md, references/style-examples/ (your 3 reference thumbnails), new style 'box' + italic badge labels in scripts/thumbnail.py, scripts/subject_mask.py.
  python3 scripts/thumbnail.py art.png out.png --text "Rs 500 KA SACH" --hero-word SACH --style box --label "PLACEBO MONEY" --position top-right --upload --preview
  Output is 3840x2160 by default; --upload also writes a JPG under 2 MB for YouTube. Old outline/sticker looks are retired (use --style classic only if you ask).

v7 = v4 + reel cover (the v5 text-behind effects were removed on request).
  references/reel-cover.md + scripts/reel_cover.py: paste-ready REEL COVER PROMPT (9:16, waist crop, face unchanged, cinematic blur, head glow, object in hand, 3-6 words with one yellow keyword) and a local builder.
  pip install pillow numpy opencv-python rembg onnxruntime   (rembg optional, better cut-out)
  python3 scripts/reel_cover.py me.jpg cover.png --text "UPSCALE BLURRY IMAGES TO 4K" --keyword 4K --mood tech
  Also writes cover_safe.png (Reels UI zones + profile-grid crop).
