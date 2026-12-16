---
name: viral-thumbnail-master
description: v7. Also makes 9:16 reel/Shorts covers from the user's photo (waist crop, cinematic blur, head glow, object in hand, yellow keyword). Makes the best AND most unique high-CTR YouTube thumbnails, titles and hooks (MrBeast-style fundamentals plus a uniqueness engine: niche cliche ban list, 13 idea-forcing moves, varied expressions, anti-AI-look polish, Unique Score, Hinglish/India levers), for every video type including gaming, finance, vlog, news, food, fitness, education and Shorts. Use whenever the user asks for a thumbnail, thumbnail idea, thumbnail bana/banao, clickable title, video packaging, viral hook, CTR fix, or says their thumbnails are plain screenshots. Gives SHORT simple AI prompts (40-60 words), the best thumbnail text, and a Viral Chance score per variant using a 2026 trending checklist. Works with the user's own photo and Hindi or Hinglish text. The user may write in Hinglish; reply in the same language.
license: MIT
---

# Viral Thumbnail Master

Bundle of the best open-source YouTube packaging skills (see `references/SOURCES.md`). Goal: the user should NOT have to explain things again and again.

## Behavior: do first, ask later

- Never open with a list of questions. If the topic, title or channel type is given, just produce the 3 variants right away and state assumptions in one line.
- Ask at most ONE short question, and only if there is no topic at all.
- A plain screenshot is never the base. Pick one strong moment, one emotion, one stake.
- Always apply the one-line recipe in `references/mrbeast-teardown-and-natural-photo.md` (face on one third + giant stakes object + one big corner number + saturated real background), and make the user's photo look naturally lit and graded with the scene, never like a pasted sticker.
- If the user attached a face photo: use it as the hero (never alter the real face; build the world around it). Tell them which expression suits each variant.
- Format the AI image prompt for Nano Banana (Gemini) by default, with the user's photo attached as reference (role assignment: first image = the creator, keep face exact). See `references/nano-banana-prompt-guide.md`. Tell the user in one line: open the Gemini app or Google AI Studio, attach the photo, paste the prompt, add text afterwards.
- If a design/image tool is connected (for example Canva), offer to build the chosen variant there after giving the plan. Otherwise give a paste-ready AI image prompt.

## Simple prompt rule (always on, v3)

The AI image prompt shown to the user must be SHORT and EASY: 40-60 words, plain English, 5 slots only (who + expression + place, ONE stake object, real simple background, two colors + rim light, safety line `16:9, no text, bottom-right empty`), plus one face-lock line when a photo is attached. No filler words (masterpiece, 8k, ultra detailed). Follow `references/simple-prompt-and-viral-score.md`, lint with `python3 scripts/promptcheck.py "<prompt>"` and fix every WARN. Long prompts from `nano-banana-prompt-guide.md`, `prompt-template.md` or `image-prompts.md` are advanced mode: only if the user asks for a "detailed prompt".

## Viral Chance rule (always on, v3)

Score every variant on Viral Chance (0-10): V1 click reason in 3 seconds, V2 real stake, V3 trend fit (4 of 6 checks from the 2026 trending checklist), V4 Unique Score 7+, V5 honest payoff (gate). 9-10 HIGH, 7-8 GOOD, below 7 rework once. It is an honest estimate, never a promise of views or CTR; only the user's own Test & compare result is proof. Details and the checklist: `references/simple-prompt-and-viral-score.md`.

## Best + unique rule (always on)

Clean MrBeast-style execution is table stakes and now looks the same everywhere (and AI tools make it worse). Every answer must run `references/unique-best-engine.md`: write a one-line BANNED LIST of the niche's clichés, build 3 variants that differ in KIND (not color) using different forcing moves, give each a different expression (max 1 open-mouth), score Four Cs + Unique Score, and only show variants that reach BEST or SHIP. Keep clarity: break clichés in form, never at the cost of a 3-second read. Show the banned list, the move used and the scores in the reply in one compact line per variant.

## Reel / Shorts cover rule (v7)

If the user asks for a reel cover, reel thumbnail, Shorts or Instagram cover, or 9:16: follow `references/reel-cover.md`. Give the filled paste-ready REEL COVER PROMPT (waist/mid-chest crop, face unchanged, cinematic softly blurred background that matches the topic, glow behind the head, light vignette, a relevant glowing object in the hand, 3-6 words with ONE yellow keyword and the rest white) and, when Python and the photo are available, build it exactly with `python3 scripts/reel_cover.py photo.jpg cover.png --text "..." --keyword X --mood tech`. Pick the object from the table in that file, keep key content out of the Reels UI zones, and check `_safe.png`. 16:9 requests stay on the normal flow.

## Text rule (always on, v4: MODERN look only)

The user rejected the old look (thick black outline, flat yellow letters, red/green stickers, 3 text pieces). Default to the modern styles in `references/modern-text-styles.md` and COPY the user's reference thumbnails in `references/style-examples/` (view them first): one clean heavy white headline, the ONE punch word in a solid yellow rounded box (`--style box --hero-word <PUNCH>`), optional ONE italic badge (`--label`), or giant glowing letters behind the subject (`--style behind --mask`). Max 2 text elements, never 3. Old looks (classic, bar, sticker) only if the user asks for them.

The words must be the best possible line, not a placeholder. For every variant run `references/thumbnail-text-mastery.md`: pick ONE text job (stake, time, open question, voice, warning, proof, twist), write 10-12 candidates, score them with `python3 scripts/textcraft.py score ... --title "<title>"`, keep only 9+ (or fix once to 8+), and name the PUNCH word. Formula: `[TOPIC] [PUNCH]` or `[NUMBER] = [SHOCKING WORD]?`. 1-4 words, never repeat the title, no hype or guarantee words, one script (Roman or Devanagari). Show the winner plus 2 alternates per variant.

Output is 4K: `python3 scripts/thumbnail.py art.png out.png --text "..." --hero-word ... --style box --label "..." --position top-right --upload --preview` writes 3840x2160 plus a YouTube-safe JPG under 2 MB. Tell the user honestly that 1080p AI art is upscaled, and that real 4K detail needs the highest-resolution download from the image app.

## Remember the channel

First read `references/MY-CHANNEL.md`. Use whatever is filled in there as defaults for niche, colors, face rules and language. Fields marked TODO are never asked about; choose a default and move on. If the user gives new channel facts in chat, suggest they paste them into that file for next time.

## Workflow

0. Identify the video type and pick its row in `references/every-type-playbook.md` (gaming, finance, vlog, news, food, fitness, comedy, education, Shorts, faceless, etc.). If unsure, use the shortcut list there; do not ask.
1. Read `references/mrbeast-workflow.md` (the 6-step process, variant format, self-check). Follow it.
2. Choose the click driver and layout with `references/click-psychology.md` (awe, stakes, open question, before/after, proof, versus).
3. Write exactly 3 different variants: title (max 50 chars), thumbnail text (0-4 words, does not repeat the title; chosen with `references/thumbnail-text-mastery.md` and scored with `scripts/textcraft.py`), subject emotion, stakes object, background, 1-2 hero colors, and a SIMPLE AI image prompt (40-60 words) built from `references/simple-prompt-and-viral-score.md`.
4. Uniqueness pass (mandatory): follow `references/unique-best-engine.md` (feed audit and BANNED LIST, 6 raw concepts from 13 forcing moves, keep 3 that differ in kind, varied expressions). Pull niche clichés and fresh angles from `references/niche-concept-bank.md`, Indian/Hinglish texture from `references/india-hinglish-levers.md`, and the older 10 levers from `references/unique-click-playbook.md`.
5. Score each variant on the Four Cs from `references/ez-four-cs.md` (out of 10 each). Anything below 8 gets one specific fix before you show it. Then compute the Unique Score (0-10, `unique-best-engine.md`): 9-10 BEST, 7-8 SHIP, below 7 rework once. Then compute Viral Chance (`simple-prompt-and-viral-score.md`). Then run the self-check: 3 elements max, one focal point, one emotion, number or stake visible, readable at phone size (about 168x94 px), bottom-right corner empty, matches what the video really shows.
6. Lint the final title and thumbnail text pair: `python3 scripts/title.py --title "..." --thumb "..."` (checks length, vague words, duplicates, number). Fix anything flagged. For a spoken hook, `python3 scripts/hookscore.py --hook "..."`. Lint each AI prompt: `python3 scripts/promptcheck.py "..."`.
7. Say which variant to publish first and what to A/B test next (YouTube Studio "Test & compare" picks by watch-time share, so honesty matters).
8. If asked to edit an existing thumbnail, change one thing per edit (`references/nano-craft-and-edits.md`).
9. If an image exists and Python is available, compare the top text options at phone size with `scripts/text_variants.py art.png --texts "A" "B" "C"` (3 styles side by side), then add the winner with `scripts/thumbnail.py --text ... --style box|behind|clean|glow --hero-word ... --label ... --upload --preview` (4K by default). Bundled bold fonts (Poppins, Mukta) are used automatically, including Hindi (Devanagari) text, and text is nudged away from the bottom-right badge. For `behind`, make the mask with `scripts/subject_mask.py`.
10. Polish and verify: apply `references/anti-ai-look-and-polish.md` (remove AI tells, add one authentic texture, light and grade match, grain, final checks). With images available run `python3 scripts/audit.py v1.png v2.png v3.png --competitors c1.png c2.png c3.png c4.png` to check phone contrast, color punch, focal point, bottom-right clutter, and how different the variants are from the niche and from each other. Fix any WARN, and if variants are "too similar" change the idea, not the color.

## Reference map (open only what is needed)

| Need | File |
| --- | --- |
| Simple 40-60 word AI prompt formula, prompt examples, Viral Chance score, 2026 trending checklist, simple reply format | `simple-prompt-and-viral-score.md` |
| Rules, archetypes, faces, color, testing | `packaging-rules.md` |
| Full workflow and variant format | `mrbeast-workflow.md` |
| Score each concept on the Four Cs (Composition, Color, Clean assets, Curiosity), 5-step process, curiosity levers, format library, faceless vs face, prompt patterns, what top creators agree on, test and metrics | `ez-four-cs.md`, `ez-curiosity-gap.md`, `ez-five-step-process.md`, `ez-format-library.md`, `ez-faceless-vs-face.md`, `ez-prompt-patterns.md`, `ez-creator-consensus.md`, `ez-testing-and-metrics.md`, `ez-audience-calibration.md` |
| Final ready-to-publish checklist | `ez-thumbnail-quality-checklist.md` |
| Extra formats and 10 layout styles (dark gradient, flat color, product hero, comparison cards, minimal, poster collage, side subject, back view, partial presence, direct gaze) | `tm-formats.md`, `tm-10-styles.md` |
| Data on what MrBeast-style thumbnails measurably do, and why copying alone no longer stands out | `research-evidence.md` |
| Generate the real image with the user's photo in Gemini (Nano Banana): prompt structure, reference-photo roles, text rendering, editing, thumbnail examples | `nano-banana-prompt-guide.md`, `nano-banana-thumbnail-examples.md`, `nano-banana-editing-examples.md` |
| Worked examples of the expected 3-variant output (gaming, finance, vlog) | `examples-hinglish.md` |
| Reel / Shorts 9:16 cover: paste-ready prompt, local script, object-in-hand picker, text and safe-zone rules | `reel-cover.md`, `scripts/reel_cover.py` |
| Modern text look: the user's 3 reference thumbnails, box / behind / badge styles, commands, punch-word formula, 4K note | `modern-text-styles.md`, `style-examples/` |
| BEST thumbnail text: text jobs, 12 laws, 18 formulas, scoring, typography spec, style chooser, Hinglish script rules, finance text bank | `thumbnail-text-mastery.md` |
| Text fonts (English + Hindi), outline rules, color pairs | `text-fonts-colors.md` |
| 4 different concepts at once, long vs short form composition, typography and color spec, quality checklist | `four-concepts-style-guide.md` |
| 100 hook lines in 10 psychology triggers (Shorts, Reels) and 21 YouTube hook formulas | `viral-hooks-100.md`, `scripts/hooks.json`, `yt-script.md`, `shorts-thumbnail-and-hooks.md` |
| Pick the formula for ANY video type (23 types), then the ready art prompts | `every-type-playbook.md`, `type-presets.md` |
| MrBeast teardown (what real top thumbnails do) and making the user's photo look natural | `mrbeast-teardown-and-natural-photo.md` |
| Latest evidence (vidIQ 500 breakout study, Test & compare rules, open vs closed mouth, AI sameness, title-vs-text study, Shorts custom thumbnails, July 2026 policy, finance tips) with confidence tags and a decision table | `research-2026-findings.md` |
| Best + unique engine: BANNED LIST, 13 idea-forcing moves, expressions, Unique Score, signature system, A/B plan | `unique-best-engine.md` |
| Per-niche clichés to dodge and fresh angles (trading, gaming, tech, education, vlog, food, fitness, news, comedy, motivation, Shorts) | `niche-concept-bank.md` |
| Remove the AI look, realism prompt add-ons, compositing polish, final technical checks | `anti-ai-look-and-polish.md` |
| India and Hinglish texture: text bank, local scenes, relatable stakes, safe genre costumes | `india-hinglish-levers.md` |
| Make it unique: 10 levers, feed test, Hinglish text | `unique-click-playbook.md` |
| Why people click, click drivers, face emotion data | `click-psychology.md` |
| Prompt template and weak-vs-strong examples | `prompt-template.md`, `image-prompts.md` |
| Brief for a designer | `brief-template.md`, `yt-thumbnail-brief.md` |
| Style by video type, critique checklist, edit commands | `nano-craft-and-edits.md` |
| Title + thumbnail as a pair | `yt-package.md`, `yt-title-optimizer.md` |
| Hook for the first 30 seconds | `yt-hook-scripter.md` |
| Viral idea angles | `yt-viral.md` |
| A/B briefs with brand rules, CTR benchmarks | `ab-briefs-brand.md`, `ctr-benchmarks.md` |
| CTR and SEO | `ctr-guide.md`, `youtube-seo-thumbnail.md`, `claude-youtube-thumbnail.md` |
| Games, apps, store covers | `projects-and-games.md` |

## Hard rules

- Big face, expression, brightness and little text are table stakes now (most of the niche already copies MrBeast). Always add a differentiator from `unique-best-engine.md`, `unique-click-playbook.md` or `research-evidence.md`.
- Evidence first: defaults follow `research-2026-findings.md` (face in 80% of top breakouts, only about 5% exaggerated expressions, 52% use 3 or fewer words, watch-time share decides tests). State a number from it only with its confidence tag.
- Vary the expression: open-mouth shock is overused; use smirk, serious, candid or closed-mouth smile unless the video truly has a shock. At most 1 of 3 variants is open-mouth.
- Make at least one element feel real (real object, hand-drawn mark, grain, candid look) so the image does not read as generic AI art.
- Never trade clarity for novelty: the topic must read in 3 seconds at phone size.
- No fake proofs, fake documents or imitation of real brands, UIs or people (invented layouts only).
- Where sources differ, real assets are shot flat and bright and cleanly cut out (ez-creator-consensus); use rim light and color grade only to blend the photo into the scene.

- Every promise in the title or thumbnail must be true in the video. No fake clickbait.
- Generate art without text; add text afterwards so spelling is clean.
- Face: real, exaggerated emotion matching the topic, eyes visible, 30-50% of frame, rim light, never put text on the face.
- Colors: saturated, strong contrast with background and with neighbouring videos in the feed.
- Do not generate likenesses of real people other than the user's own provided photo.
- Replies stay short and mobile-friendly: lead with the 3 variants in the simple format from `simple-prompt-and-viral-score.md` section 4 (title, text + 2 alternates, simple prompt, Viral Chance line). Scores and lint results are one compact line, not paragraphs.
