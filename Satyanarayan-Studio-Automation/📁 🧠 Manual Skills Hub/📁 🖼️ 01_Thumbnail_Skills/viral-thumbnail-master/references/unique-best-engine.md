# Unique-Best Engine (run on EVERY thumbnail request)

Goal: not just a "good MrBeast-style" thumbnail, but one that is clear, clickable AND does not look like the rest of the feed.
Own synthesis of the bundled rules plus public 2025-26 creator guidance (vidIQ on AI "sameness", Upstream on open-mouth fatigue). Directional, not a law: always confirm with YouTube "Test & compare".

## Why this exists

- Big face + open mouth + bright colors + big text is now the default everyone (and every AI tool) produces. Clean execution of the default = invisible.
- AI tools are good at "looks polished", weak at curiosity and originality; they recombine what already exists. So the skill must inject the originality on purpose.
- Faces still help (vidIQ June 2026: a face in 80% of the top 50 breakouts; Upstream's 2025 study: about +36% on average, multiple faces beating one), but exaggerated expressions are only about 5% of breakouts, and MrBeast reported watch time rising after he closed his mouth in thumbnails (X post, Sep 2023). Genuine, matching, mid-action or closed-mouth expressions are the safer winners. Details and confidence tags: `research-2026-findings.md`.
- YouTube judges by watch-time share, so the most unique thumbnail is worthless if it over-promises.

## The loop (do it in this order, silently, then show only the result)

1. **Feed audit (60 sec).** Picture, or ask `scripts/feed.py` / `scripts/audit.py --competitors` with 4 real thumbnails from the same niche. List the 5 things most of them share (arrow, shock face, neon glow, same chart, same red/yellow). That list is the **BANNED LIST** for this brief. Write it in one line: `Banned: red arrow, open-mouth shock, neon glow, green/red candles, rocket emoji`.
2. **Generate 6 raw concepts, each from a different forcing move** (section below). Do not stop at the first idea.
3. **Kill 3.** Drop any concept that fails the 5-word test ("bacha lift me fas gaya"), is not true in the video, or only changes the BANNED items cosmetically.
4. **Keep 3 that differ in kind**, not in color: e.g. A = face + object, B = no-face evidence shot, C = genre costume. Three near-identical shocked faces count as one variant.
5. **Assign each a different expression** (see Expressions). At least one of the 3 must not be an open mouth.
6. **Score** each: Four Cs (`ez-four-cs.md`, each /10) + Unique Score (below). Gate: every C >= 8 and Unique >= 7, else one specific fix, re-score once.
7. **Polish and check** with `anti-ai-look-and-polish.md` and `scripts/audit.py`.
8. **Recommend** the first variant to publish and an A/B plan where the 3 test thumbnails differ by one big idea each.

## 13 forcing moves (use a different one per concept)

1. **Invert**: show the quiet aftermath or the loser's side instead of the win ("haar ke baad", an empty chair, a dead phone).
2. **Scale shift**: one familiar object at an impossible size next to a normal person or hand.
3. **Material swap**: the topic made of the wrong stuff (a chart made of tea leaves, a car made of Rs 500 notes, a candle made of ice).
4. **Genre costume**: dress the topic as another format: movie poster, court evidence photo, hall ticket, newspaper front page, hospital report, boarding pass, cricket scoreboard, WhatsApp chat, wanted poster. Use invented layouts only, no real brand logos.
5. **Real evidence**: a photographed or screenshotted real artifact (printed chart with pen marks, crumpled receipt, cracked phone, hand-written notebook page) instead of a rendered glow.
6. **Extreme close-up**: only eyes, one hand, one number, one object, filling the frame.
7. **Odd camera**: top-down, fisheye, very low angle, CCTV, over-the-shoulder, through a keyhole or window.
8. **Human proxy**: a second face reacts (mom, friend, boss, kid). Reaction of someone else can say more than your own.
9. **Remove the face on purpose**: hands, back view, silhouette, mascot. Strong when the niche is all faces.
10. **Timestamp**: a visible clock, "Day 47", date on a receipt, countdown, "last 3 seconds".
11. **Rule twist**: one weird constraint written as the idea ("bina stop loss", "sirf 1 candle", "0 se shuru").
12. **Calm vs chaos**: a calm subject in a chaotic scene, or a chaotic subject in a spotless scene.
13. **Hand-made mark**: a real hand-drawn circle, underline or scribble in marker. Imperfect marks feel human and are rare in AI-polished feeds.

## Expressions (avoid "all shocked")

| Expression | Use when |
| --- | --- |
| Closed-mouth smirk / smug | "main jeet gaya", tips, secrets |
| Friendly smile | trust, education, "easy hai" |
| Dead-serious stare | risk, warning, big money |
| Candid mid-action (looking at the object, not the camera) | story, process, curiosity |
| Quiet dread / strain (jaw tight, eyes wide, no open mouth) | danger, loss, deadline |
| Open-mouth shock | only when the video truly has a shock; max 1 of 3 variants |

Never alter the user's real face. Ask for the expression in the prompt and shoot several takes if possible.

## Unique Score (0-10, two points each)

| # | Question | Pass = 2 pts |
| --- | --- | --- |
| U1 | Does it break at least one item on the BANNED LIST in form (not just color)? | yes |
| U2 | One-second difference: next to 4 niche thumbnails (`audit.py --competitors`) is it clearly different in color mix and layout? | audit "distinct" or visual yes |
| U3 | Own-able idea: a combination of 2+ things that usually do not appear together, and it is not a copy of one known thumbnail? | yes |
| U4 | Authentic texture: at least one real or imperfect element (real photo, grain, hand mark, real object, natural expression)? | yes |
| U5 | Series signature: uses the channel's signature color or element from `MY-CHANNEL.md` without hurting clarity? | yes |

Verdict: **9-10 = BEST**, **7-8 = ship and A/B**, **below 7 = rework**: name the weakest question, give one fix, re-score once. Honesty gate overrides everything: if the video cannot show the promise in the first 30 seconds, reject the variant.

## Clarity guard (uniqueness must not cost clicks)

Break the cliché in FORM, never in clarity. After the change a stranger must still say "what is this video about" in 3 seconds (vidIQ's three Cs: Curiosity, Clarity, Contrast). If a unique idea needs explaining, simplify it. Run:
- **Stranger test**: show to someone who has not seen the video; ask what it is about and whether they would click. Their answer beats any AI opinion.
- **Squint test**: shrink to about 168x94 px or blur your eyes; the subject and the stake must survive.
- **Dark and light feed test**: `scripts/feed.py` with and without `--light`.

## Thumbnail text and title as a pair

In a 2026 sample of 1M+ view videos, 46% of thumbnails with text were fully complementary to the title and only 4% repeated it exactly. So: title = what, thumbnail text = new stake, proof or reaction; or no text at all when the image already carries it.

## Platform guardrails (2026)

No fake realistic scenes of events that did not happen (AI-disclosure rules), no AI "expert" persona for finance advice (monetization guidance from 16 Jul 2026), no shock without payoff. Source and confidence: `research-2026-findings.md` sections 9-10.

## Signature system (so people learn to recognise you)

Pick once, write into `MY-CHANNEL.md`, reuse across videos while the subject changes:
1. One signature color (a color nobody in the niche owns, on a complementary background).
2. One recurring element (a mascot, a prop, a sticker shape, a border, a pose).
3. One layout skeleton (for example subject on left third, object on right two thirds).
4. One text style (font, stroke color, max 4 words).
Rotate a visible twist about every 5th video so the format does not tire viewers.

## A/B plan that teaches you something

- YouTube "Test & compare" takes up to 3 thumbnails, rotates them for about 2 weeks and picks by watch-time share (results: Winner / Preferred / None). Small channels may not get enough data to be conclusive; run tests across several videos and judge on trends. Start on a few older videos, as YouTube suggests.
- The 3 test thumbnails should be 3 different IDEAS (for example face + object / no-face evidence / genre costume), then in the next round change ONE variable (expression, color, text vs no text).
- Log the winner's lever in `MY-CHANNEL.md` (`best_video_so_far`) so the next brief starts from it.

## Output addition (append to each variant from `mrbeast-workflow.md`)

```markdown
- **Unique angle:** <forcing move used> | breaks: <banned item>
- **Expression:** <exact expression>
- **Scores:** Composition x/10, Color x/10, Clean assets x/10, Curiosity x/10 | Unique x/10 -> BEST / SHIP / REWORK
```
