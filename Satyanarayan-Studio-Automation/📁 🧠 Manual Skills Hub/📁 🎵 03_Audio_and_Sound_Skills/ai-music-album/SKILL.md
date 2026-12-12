---
name: ai-music-album
description: "End-to-end AI music album production workflow covering sonic bible design, cohesive tracklist arc, lyricism, Suno/Udio prompting, FFmpeg/432Hz mastering, loudness normalization, and release packaging."
---

# AI Music Album Production (`#39`)

Structured production system for creating cohesive multi-track AI music albums (concept, style consistency, lyrics, stems, mastering, cover art, and distribution metadata).

## When to Activate
- Producing a cohesive EP/album (instrumental score, lo-fi study pack, cinematic soundtrack suite, or vocal record) rather than disconnected one-off tracks.

## 5-Phase Album Workflow
1. **Sonic Bible & Album Arc**:
   - Define unified BPM range, key palette, lead instrumentation, vocal timbre persona, and 8–12 track energy curve (Opener -> Rise -> Centerpiece -> Breather -> Finale).
2. **Prompt & Lyric Architecture**:
   - Lock consistent genre/production style tags (`[Tempo]`, `[Instruments]`, `[Mix Texture]`, `[Vocal Register]`) while varying emotional progression per track.
   - Craft singable phrasing with natural breath pauses, internal rhyme, and memorable chorus hooks (zero generic AI cliché metaphors).
3. **Generation & Seed Consistency**:
   - Generate stems/takes in batches; enforce consistent stereo image and room ambience across adjacent tracks.
4. **FFmpeg & Studio Audio Mastering**:
   - Balance integrated loudness consistently across tracks (`-14 LUFS` streaming target, true peak `<= -1.0 dBTP`) via FFmpeg `loudnorm`, smooth fade transitions/crossfades, optional 432Hz tuning (`golden-ratio-432hz-audio-harmonizer`), and spectral check.
5. **Visual Cover & Release Package**:
   - Generate 1:1 album cover + cohesive visualizers (`canvas-design` / `gpt-image-2-skill`), track metadata/ISRC/BPM sheet, and YouTube full-album compilation video (`ai-video-toolkit`).
