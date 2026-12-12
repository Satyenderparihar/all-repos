# Evidence: what data says about MrBeast-style thumbnails

Summary (in my own words, with numbers) of a public student research project: "The MrBeast Effect: A Computational Analysis of YouTube Thumbnail Evolution (2014-2025)", Lucas Trinh and Zachary Chen, 2026 HTCC Conference, repo `lukietee/HTCCResearch`. It analysed 6,753 thumbnails from 22 channels over 11 years plus 309 MrBeast reference thumbnails. The repo has no license, so nothing is copied from it. It is small-scale, entertainment-focused and not peer reviewed; the authors themselves say it does not prove causation.

## Measured traits of MrBeast thumbnails vs a 2015 baseline

| Trait | MrBeast | 2015 baseline | Change |
| --- | --- | --- | --- |
| Faces per thumbnail | 1.37 | 0.78 | +76% |
| Body coverage | 0.41 | 0.24 | +74% |
| Smile score | 0.44 | 0.27 | +67% |
| Mouth open | 0.175 | 0.105 | +67% |
| Brow raise | 0.33 | 0.21 | +59% |
| Largest face size | 0.087 | 0.058 | +51% |
| Brightness | 0.66 | 0.57 | +16% |

Plain meaning: more faces, bigger faces and more of the body, bigger expressions (open mouth, raised brows), brighter images, minimal text.

## The important finding: everyone is converging

- 16 of 22 channels (73%) moved toward this style between 2015 and 2025.
- Face count and face size gaps are almost fully closed (about 99-100%); body coverage 98%; mouth open 73%; smile 63%; brow raise 58%; brightness only 47%.
- Titles converged less (about 15%): first-person framing ("I survived...") reached parity and money references rose about 5x, but challenge framing and numeric hooks were still largely unadopted.

## What to do with this

1. **Table stakes:** big face, clear expression, bright image, little text. Not having these makes a thumbnail look old. Having them alone no longer makes it stand out, because most of the niche already does it.
2. **Differentiate on the unadopted parts:** numbers and stakes in the title, a strong concept (see `unique-click-playbook.md`), an odd object or hard split, a color nobody in the niche uses, a real location.
3. **Brightness is the weakest signal.** Do not brighten at the cost of contrast and clarity; separation between subject and background matters more.
4. Always run the niche feed test (`scripts/feed.py` with 4 competitor thumbnails) so the result is not just another copy of the pack.

## Other data points already in this bundle

- vidIQ breakout study (June 2026), quoted in `click-psychology.md`: 69% of 500 breakout thumbnails show a face, 56% use high contrast, median text about 5 words.
- YouTube "Test & compare" chooses by watch-time share, not clicks, so honest thumbnails win (see `ez-testing-and-metrics.md`).

Treat all of this as directional evidence, not a law. Test with real A/B results on your own channel.

## Newer data (2026)

See `research-2026-findings.md` for the vidIQ 500 breakout study (June 2026), Test & compare mechanics, the open vs closed mouth evidence and AI sameness, with confidence tags.
