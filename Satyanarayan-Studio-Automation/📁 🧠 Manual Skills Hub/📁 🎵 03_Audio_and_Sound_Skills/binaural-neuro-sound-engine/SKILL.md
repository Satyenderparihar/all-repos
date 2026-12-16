---
name: binaural-neuro-sound-engine
description: Christopher Nolan Shepard Tone & 14Hz Binaural Acoustic Synthesis Engine for Satyanarayan Studio. Procedurally generates infinite ascending Shepard Tones, 14Hz Beta suspense beds, and accelerating cinematic heartbeats using pure mathematical wave synthesis with zero dependencies.
version: 1.0.0
type: user_created_manual_skill
removable: true
author: Satyanarayan Studio
created_at: 2026-11-03T16:20:00+00:00
---

# Binaural Neuro Sound Engine // Christopher Nolan Shepard Tone & Acoustic Suspense Synthesizer

> 📱 **Universal Operating Environment**: Termux Android & Desktop Linux/macOS/Windows.  
> 🎬 **Directorial Reference**: Christopher Nolan & Hans Zimmer (*Dunkirk*, *Interstellar*, *The Dark Knight*), Vox high-tension investigative climaxes.  
> 🧠 **Psychoacoustic Science**: Infinite pitch illusion, 14Hz Beta brainwave entrainment for heightened focus, 48kHz stereo spatialization.

---

## ⚡ 1. What This Skill Does

Suspense documentaries and high-retention explainers often lose viewer retention during exposition because the audio bed remains static. The `binaural-neuro-sound-engine` solves this by synthesizing mathematical auditory tension directly in Python:

1. **The Shepard Tone Illusion (`--type shepard`)**:
   - Synthesizes 9 octave-spaced sine waves layered over a continuous ascending scale.
   - Raised-cosine Gaussian spectral window ensures that as tones fade in at the bottom and fade out at the ultrasonic top, the brain perceives an **unbroken, infinite rising pitch that never stops climbing**.
   - Triggers subconscious anticipation and dopamine retention.

2. **14Hz Beta Binaural Beat (`--type beta`)**:
   - Stereo frequency differential ($f_R - f_L = 14\text{ Hz}$) anchored around a 216Hz carrier with a sub-audible 42Hz visceral bass foundation.
   - Entrains human brainwave oscillations into the Beta frequency band (13–18Hz), associated with alert analytical focus and adrenaline.

3. **Accelerating Cinematic Heartbeat (`--type heartbeat`)**:
   - Sub-bass double-pulse ("lub-dub" at 52Hz and 66Hz) that dynamically accelerates from 65 BPM to 112 BPM.
   - Mimics elevated physiological heart rate during moments of revelation or crisis.

4. **Master Nolan Hybrid Climax (`--type hybrid`)**:
   - Merges all three layers into a single broadcast-grade master suspense bed.

---

## 🚀 2. CLI Usage & Commands

```bash
# Generate a 15-second infinite Shepard Tone for a narrative climax
python3 ~/.gemini/config/skills/binaural-neuro-sound-engine/scripts/synth_binaural.py \
  --type shepard \
  --duration 15.0 \
  --output /storage/emulated/0/Satyanarayan_Studio/<Project>/03_Audio/shepard_climax.wav

# Generate a 30-second 14Hz Beta suspense bed
python3 ~/.gemini/config/skills/binaural-neuro-sound-engine/scripts/synth_binaural.py \
  --type beta \
  --duration 30.0 \
  --output /storage/emulated/0/Satyanarayan_Studio/<Project>/03_Audio/binaural_bed.wav

# Generate the full Hans Zimmer / Nolan tension climax
python3 ~/.gemini/config/skills/binaural-neuro-sound-engine/scripts/synth_binaural.py \
  --type hybrid \
  --duration 20.0 \
  --bpm_start 60 \
  --bpm_end 115 \
  --output /storage/emulated/0/Satyanarayan_Studio/<Project>/03_Audio/nolan_tension_hybrid.wav
```

---

## 🎚️ 3. Directorial Sound Mixing Rules

- **Timeline Placement**: Place the Shepard Tone starting at ~65% of the video duration (Act 2 Climax entrance) building all the way to 80% (Resolution).
- **Volume & Voiceover Ducking**: Mastered to `-24dB` to `-28dB` beneath the primary voiceover. Never overpower spoken dialogue.
- **Headphone Stereo Separation**: Preserves distinct left and right channel phase shifts for true binaural entrainment.
- **Master Project Storage**: Always saved in the video's isolated `03_Audio/` subfolder per Rule 1.6.
