# Anti-AI look + final polish

AI art that is clean and glossy is now everywhere, which makes feeds look alike ("sea of sameness"). Use AI for the raw material, then make it look shot, composited and human. Own synthesis with public creator guidance; test the result.

## The AI tells (remove them)

- Over-smooth plastic skin, beauty-filter glow, identical symmetrical lighting on everything.
- Neon rim glow on every edge, everything lit like a game render.
- Perfect, clean, empty backgrounds; no dirt, wear or clutter you would see in real life.
- Hands, fingers, teeth or text that are slightly wrong; garbled signs and logos.
- Face pasted as a sticker: lighting direction or color temperature does not match the scene.
- Stock "cinematic teal and orange" grade on everything.
- Too many small things competing (information-heavy layouts).

## Realism add-ons for Nano Banana / any image prompt

Append to the scene description (keep "first image = the creator, keep the face exact"):

```
Shot on a real camera, 35mm lens, natural skin texture with visible pores and slight imperfections, flyaway hairs, one main light from the left with soft natural shadow, practical background light, slight film grain, no beauty smoothing, no HDR glow, no neon outline, real-world clutter and wear in the background, no text, no logos, bottom-right corner empty.
```

Negative list to add when the tool supports it: `plastic skin, airbrushed, over-sharpened, extra fingers, warped hands, garbled text, watermark, symmetrical glow, stock photo look`.

## Authentic-texture checklist (get at least 1, ideally 2)

- A real photographed object or screenshot instead of a generated one.
- A hand-drawn marker circle or underline (draw it yourself in Canva / Photoshop with a rough brush, not a perfect vector).
- Candid mid-action expression, eyes on the object.
- Film grain 2-4% over the whole frame, slight vignette.
- One honest imperfection: coffee ring, creased paper, scuffed edge, reflection on glass.
- "Anti-trend" option: a plain unedited candid or one simple screenshot with ONE annotation, when the niche is over-produced.

## Compositing polish (when the face and scene are separate layers)

1. Match light direction and color temperature of the face to the scene; add a thin rim light only from the side the scene light comes from.
2. Cut out cleanly, feather the edge 1-2 px, add a soft contact shadow.
3. Grade the whole image together (one curve, one saturation pass), then add grain.
4. Make the subject the brightest, most saturated, sharpest part; darken or blur the background a little.
5. Sharpen last, once, at export size.
6. Text last (`scripts/thumbnail.py`): max 4 words, thick stroke, never on the face, never bottom-right.

## Final technical checks (all must pass)

- 1280x720 (16:9), under 2 MB, high resolution, not blurry when zoomed.
- Readable at about 168x94 px: run `python3 scripts/thumbnail.py ... --preview` and `python3 scripts/audit.py your.png`.
- Works in dark mode and light mode feeds (`scripts/feed.py`, with and without `--light`).
- Bottom-right empty (YouTube duration badge); face not covered by the timestamp.
- Also look at it on a real phone, dimmed, at arm's length, and on a TV-size view if the audience watches on TV.
- Stranger test passed: they say the right topic in 3 seconds.

## Safety and honesty

- Do not generate likenesses of real people other than the user's own provided photo.
- No fake documents, fake profit proofs, fake brand logos or UI that imitates a real company. Invented, generic layouts only.
- The thumbnail's promise must appear in the first 30 seconds of the video.
