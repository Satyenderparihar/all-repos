---
name: reels-scripting-skill
description: "Reverse-engineers high-performing Instagram Reels and YouTube Shorts into structural beat maps and rewrites them naturally in your authentic brand voice."
---

# Reels Scripting Skill (`#07`)

Deconstructs viral short-form videos into replicable retention mechanics and drafts original 30–60s scripts tailored to your voice profile.

## When to Activate
- Modeling a reference Instagram Reel or YouTube Short structure without copying wording.
- Writing 9:16 vertical short scripts engineered for high 3-second hold rate, rewatches, and shares.

## Reverse-Engineering Blueprint
1. **Structural Audit of Reference Reel**:
   - **0:00–0:03 (Visual + Audio Pattern Interrupt)**: Isolate the exact opening tension (bold claim, visual contrast, forbidden question).
   - **0:03–0:15 (Stakes & Open Loop)**: Identify what unfinished question forces viewers past second 10.
   - **0:15–0:45 (Escalating Beat Ladder)**: Break body into 3–5 punchy beats separated by `but / therefore` causal pivots (never flat `and then` lists).
   - **0:45–End (Payoff + Seamless Loop)**: Verify whether the ending sentence phonetically/conceptually loops back into Line 1.
2. **Original Voice Rewrite**:
   - Load creator voice rules (`voice-builder-skill`) + strip robotic AI transitions (`humanizer-skill` / `beautiful-prose-skill`).
   - Output clean **table + spoken `LINES.tsv`-ready script** with:
     - `Timestamp | Spoken Line (pure prose, 0 bracket tags) | On-Screen Kinetic Text (<=5 words) | Visual B-Roll / Camera Cue`
3. **Studio Production Handoff**:
   - Hand off directly to `ig-reel` / `insta-reels` or `studio.py` (`LINES.tsv` -> Cartesia TTS -> 9:16 Google Flow visuals -> Remotion captions).
