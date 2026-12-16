---
name: cinematic-sound-bed-mixer
description: Dynamic Sidechain Ducking & -14 LUFS Audio Master for Satyanarayan Studio. Automatically ducks background music by -18dB during voiceover, elevates it during pauses, and masters the final audio mix to YouTube's broadcast -14 LUFS standard.
version: 1.0.0
type: user_created_manual_skill
removable: true
author: Satyanarayan Studio
created_at: 2026-11-03T17:10:00+00:00
---

# Cinematic Sound Bed Mixer // Sidechain Ducking & -14 LUFS Broadcast Master

> 📱 **Universal Operating Environment**: Termux Android & Desktop Linux/macOS/Windows.  
> 🎚️ **Engineering Standards**: EBU R128 / YouTube Broadcast Standard (-14 LUFS integrated, -1.0 dBTP true peak).  
> 🛠️ **Architecture**: Dynamic FFmpeg sidechain compression with adaptive attack/release times.

---

## ⚡ 1. What This Skill Does

1. **Intelligent Dynamic Sidechain Compression**:
   - Reduces background music by `-18dB` the instant vocal consonants occur.
   - Raises music by `+6dB` during natural spoken gaps ($>0.4\text{s}$) to maintain emotional momentum.
2. **True Peak & Broadcast Loudnorm**:
   - Mastered to exact `-14 LUFS` to prevent YouTube's automatic compression penalty.
3. **Project Isolation**:
   - Automatically saves final mix into `03_Audio/Full_Mix.wav` per Rule 1.6.

---

## 🚀 2. CLI Usage & Commands

```bash
# Mix and master voiceover and BGM
python3 ~/.gemini/config/skills/cinematic-sound-bed-mixer/scripts/mix_sound_bed.py \
  --voice /storage/emulated/0/Satyanarayan_Studio/<Project>/03_Audio/Voiceover.wav \
  --bgm /storage/emulated/0/Satyanarayan_Studio/<Project>/03_Audio/BGM.wav \
  --output /storage/emulated/0/Satyanarayan_Studio/<Project>/03_Audio/Full_Mix.wav
```
