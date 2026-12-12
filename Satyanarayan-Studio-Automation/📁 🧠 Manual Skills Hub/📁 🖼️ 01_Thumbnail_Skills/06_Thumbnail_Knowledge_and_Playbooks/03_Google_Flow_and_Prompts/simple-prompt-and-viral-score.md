# Simple Prompt + Viral Chance (v3, always on)

Goal: the prompt the user pastes must be SHORT and EASY, but still produce the best result. The old long prompts in other files are "advanced mode": use them only if the user asks for a "detailed prompt".

Everything below is pulled from the bundled repo files (`mrbeast-teardown-and-natural-photo.md`, `unique-best-engine.md`, `research-2026-findings.md`, `thumbnail-text-mastery.md`). Numbers keep their confidence tags from `research-2026-findings.md`.

## 1. Simple prompt rule

- 40-60 words, max 70. Five short lines or one short paragraph.
- Plain English (image models follow English best), even when the user writes Hinglish. Only the thumbnail TEXT can be Hinglish, and it is added after the art, never inside the AI prompt.
- Only the 5 slots below. No filler: no "masterpiece", "8k", "ultra detailed", "award-winning", "trending on artstation", "best quality". They add nothing and push every image to the same look.
- One idea, one emotion, one stake object, two colors.
- Always end with the safety line: `16:9, no text, bottom-right empty.`

### The 5 slots

1. **Who + expression + place:** "Man chest-up on the left third, calm serious stare"
2. **Stake object (one):** "giant stack of Rs 500 notes on the right"
3. **Background (real, simple):** "dark blurred trading desk"
4. **Color + light:** "orange and deep blue, cyan rim light on his shoulder"
5. **Safety line:** "Natural skin, real photo look. 16:9, no text, bottom-right empty."

### With the user's photo (add ONE line at the start)

`Use the attached photo as the person, keep the exact face unchanged.`

### Copy-paste template

```
[Use the attached photo as the person, keep the exact face unchanged.]
[Who + expression] on the [left/right] third. [One stake object] on the other side.
Background: [real simple scene], slightly blurred. [Color 1] and [color 2], [rim light color] rim light.
Natural skin, real photo look. 16:9, no text, bottom-right empty.
```

### Examples (about 50 words each)

**Finance, face + object**
`Use the attached photo as the person, keep the exact face unchanged. Man chest-up on the left third, dead-serious stare. Right side: a phone showing a red falling chart, held in a hand. Dark blurred desk background. Red and white on deep blue, cyan rim light. Natural skin, real photo look. 16:9, no text, bottom-right empty.`

**Gaming, no face**
`Dark Minecraft cave, one huge glowing diamond block on the right two thirds, tiny player figure on the left looking up at it. Orange lava glow and black shadows. Sharp focus on the diamond. Game screenshot look, not painted. 16:9, no text, bottom-right empty.`

**Vlog / travel, candid**
`Use the attached photo as the person, keep the exact face unchanged. Woman on the left third, candid smile, looking at the snowy mountain, not the camera. Golden-hour sun, small cash notes in her hand. Warm orange and ice blue. Natural skin, real photo look. 16:9, no text, bottom-right empty.`

**Evidence / genre costume (no face)**
`Close-up of a crumpled paper receipt on a wooden desk, a hand-drawn red circle around the total, a cracked phone beside it. Warm desk lamp light, shallow depth. Red and cream. Real photo look. 16:9, no text, bottom-right empty.`

### Text goes in separately

Pick the text with `thumbnail-text-mastery.md` and score it with `scripts/textcraft.py`. Add it after the art with `scripts/thumbnail.py` or Canva. Text is never in the AI prompt (spelling stays clean).

### Lint the prompt

`python3 scripts/promptcheck.py "your prompt here"` checks word count, filler words, the safety line, photo-reference wording and the one-object rule. Fix every WARN before showing it.

## 2. Viral Chance (0-10, two points each)

An honest estimate, not a CTR prediction. It tells the user which variant to publish first. Score every variant; show only the number, the label and 6 words of reason.

| # | Question | Pass = 2 pts |
| --- | --- | --- |
| V1 | **Click reason in 3 seconds:** a stranger can say what the video is about AND wants the answer (open question, stake, versus, before/after, proof) | yes |
| V2 | **Real stake:** one visible number, time or object that is true in the video (no invented numbers) | yes |
| V3 | **Trend fit 2026:** passes at least 4 of the 6 checks in section 3 | yes |
| V4 | **Different from the feed:** Unique Score from `unique-best-engine.md` is 7 or more | yes |
| V5 | **Honest payoff:** the first 30 seconds of the video prove the promise (watch time decides tests) | yes |

- **9-10 = HIGH** publish first. **7-8 = GOOD** test it. **Below 7 = REWORK**: name the weakest question, give one fix, re-score once.
- **V5 is a gate:** if it fails, the variant is rejected no matter what the total is.
- Show it as: `Viral chance 9/10 HIGH (stake + curiosity + honest)`.
- Never write "guaranteed viral" or promise a CTR. Only the user's own Test & compare result is proof.

## 3. Trending 2026 checklist (from the repo research, 6 checks)

| Check | What the data says | Confidence |
| --- | --- | --- |
| T1 Real human face (or human proxy) | face in 80% of the top 50 breakouts | HIGH |
| T2 Genuine expression, not extreme | only about 5% of breakouts use exaggerated shock; closed mouth, smirk, serious, candid all work; max 1 of 3 variants open-mouth | HIGH / MED |
| T3 Short text or none | 52% use 3 words or fewer (including none); keep 0-4 words | HIGH |
| T4 Text adds a new fact | 46% of 1M+ view thumbnails with text were fully complementary to the title, only about 4% repeated it | MED |
| T5 One authentic texture | real object, hand-drawn mark, grain, candid look (counter to AI sameness) | MED |
| T6 Phone-size clear | one focal point, bottom-right empty, readable at about 168x94 px | design rule |

Platform guardrails that cap the score: no AI "expert" persona for finance advice, no fake realistic scenes of events that did not happen, no shock without payoff (July 2026 policy, `research-2026-findings.md` section 9).

Shorts: keep face and text in the middle band (covers render about 3:2), and note there is no A/B testing for Shorts.

## 4. Simple reply format (mobile friendly, per variant)

```
V1 - <idea in 3 words>
Title: <max 50 chars>
Text: <best line> (alt: <A>, <B>)
Prompt: <the simple prompt, 40-60 words>
Viral chance: 9/10 HIGH | Unique 8/10 | <6 words why>
```

After the 3 variants, two lines only:
- `Pehle publish: V? | Next A/B: <one variable>`
- `Prompt Gemini (Nano Banana) me photo attach karke paste karo, text baad me add karo.`

Keep the banned list as ONE line above the variants (`Banned: ...`), as `unique-best-engine.md` requires.
