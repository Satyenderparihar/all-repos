---
name: foley-sound-director
description: Broadcast Audio Engineering, Cinematic Foley SFX & Dynamic Mixing Engine for Satyanarayan Studio. Automatically analyzes scripts and shot timings to generate rich cues.tsv files featuring tactile Foley hits (paper tears, rubber stamps, cash clinks, whooshes, sub-bass risers) with dynamic music ducking (-18dB) and professional -14 LUFS mastering.
license: MIT
---

# Foley Sound Director

The master audio production and tactile sound design engine for Satyanarayan Studio. Delivers the broadcast audio richness heard in top explainers (Magnates Media, Dhruv Rathee, Vox, Lemmino).

## 👑 Broadcast Audio Standards

1. **-14 LUFS Loudness Target**:
   - Mastered to exact YouTube / Spotify loudness standard (-14 LUFS integrated, -1.0 dB True Peak).
2. **Dynamic Music Ducking**:
   - Background music runs at `-8dB` to `-12dB` during pauses and visual montage sections.
   - Automatically ducks down to `-18dB` to `-22dB` the microsecond voiceover begins.
3. **Tactile Foley Micro-Hits**:
   - Every visual hit (card pop-in, classified stamp, dollar note appearance, graph line draw) receives its thematic tactile sound:
     - Stamps → Heavy wood/rubber stamp thud.
     - Documents / Dossiers → Crisp paper rip or page slide.
     - High-Stakes Financials → Cash register cha-ching or metal coin drop.
     - Attention Hooks → Cold-open cinematic sub-bass drop at 0.05s.

## 🛠️ CLI Usage

```bash
# Generate rich cues.tsv from project's LINES.tsv
python3 ~/.gemini/config/skills/foley-sound-director/scripts/foley_autocues.py --lines LINES.tsv --output cues.tsv --bgm noir

# Available BGM profiles: noir (investigative/crime), documentary (Vox paper), energetic (high-tempo tech)
python3 ~/.gemini/config/skills/foley-sound-director/scripts/foley_autocues.py --bgm documentary
```
