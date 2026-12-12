---
name: dopamine-sound-sweetener
description: Tactile ASMR & Micro-Acoustic Foley Sweetener Engine for Satyanarayan Studio. Procedurally synthesizes high-definition tactile sweeteners (mechanical keyboard click, camera shutter, paper rustle, metallic coin ring, deep 808 sub-bass drop) using pure mathematical wave synthesis with zero dependencies.
version: 1.0.0
type: user_created_manual_skill
removable: true
author: Satyanarayan Studio
created_at: 2026-11-03T16:35:00+00:00
---

# Dopamine Sound Sweetener // Tactile ASMR & Micro-Acoustic Layering Engine

> 📱 **Universal Operating Environment**: Termux Android & Desktop Linux/macOS/Windows.  
> 🎧 **Psychoacoustic Science**: Headphone ASMR tactile micro-stimuli (tingle & presence) to eliminate auditory monotony and boost subconscious viewer retention.  
> 🛠️ **Architecture**: 100% pure Python NumPy procedural synthesis $\to$ 48kHz 16-bit Stereo PCM WAV. Zero external libraries.

---

## ⚡ 1. The 5 Tactile Sweetener Presets

1. **`mechanical_click`**: High-tactile mechanical switch "thock" (sharp 3400Hz snap + warm 280Hz housing resonance). Synchronized to typing, coding, and text reveals.
2. **`camera_shutter`**: Vintage dual-curtain mechanical leaf shutter click (open/close with spring recoil). Synchronized to Polaroid and photo pop-ins.
3. **`crisp_paper`**: Shaped noise burst crinkle mimicking fresh document/banknote handling.
4. **`deep_808_drop`**: Visceral cinematic sub-bass pitch glide from 88Hz down to 34Hz with soft saturation harmonics. Synchronized to major climax hits.
5. **`metallic_clink`**: Twin sine high-resonance metallic coin ring (2850Hz & 4220Hz). Synchronized to cash, badge, and gold reveals.

---

## 🚀 2. CLI Usage & Commands

```bash
# Synthesize a mechanical keyboard switch click
python3 ~/.gemini/config/skills/dopamine-sound-sweetener/scripts/synth_sweetener.py \
  --preset mechanical_click \
  --output /storage/emulated/0/Satyanarayan_Studio/<Project>/03_Audio/mech_click.wav

# Synthesize a cinematic 808 sub-bass drop
python3 ~/.gemini/config/skills/dopamine-sound-sweetener/scripts/synth_sweetener.py \
  --preset deep_808_drop \
  --output /storage/emulated/0/Satyanarayan_Studio/<Project>/03_Audio/sub_bass_drop.wav
```
