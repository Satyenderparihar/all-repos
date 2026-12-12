---
name: maya2-native-tts
description: Open-weight streaming multilingual Text-to-Speech (TTS) and zero-shot voice cloning for 11 Indic languages and English powered by Maya 2 Native (Maya Research).
license: Apache-2.0
---

# 🎙️ Maya 2 Native TTS & Voice Cloning Engine

Open-weight streaming multilingual Text-to-Speech and voice cloning model for **11 Indian languages and English**, with 20 built-in voice personas and ultra-low latency (~14 ms TTFA).

## 🌟 Key Capabilities
- **Languages Supported**: Hindi (`hi`), English (`en`), Marathi (`mr`), Telugu (`te`), Kannada (`kn`), Bengali (`bn`), Punjabi (`pa`), Gujarati (`gu`), Malayalam (`ml`), Odia (`or`), Tamil (`ta`), Assamese (`as`).
- **Zero-Shot Voice Cloning**: Clone any voice using 3–10 seconds of clear reference audio.
- **Real-Time Streaming**: Stream 24 kHz mono audio chunks (80 ms frames) via WebSocket or Python generator.
- **OpenAI Compatible**: Host an OpenAI-compatible HTTP `/v1/audio/speech` server.
- **Benchmarks**: Rank #2 on VoiceArena Real-Time Hindi TTS Leaderboard.

## 🚀 Usage

### 1. Python Inference
```python
from maya3 import Maya3TTS
import soundfile as sf

tts = Maya3TTS.from_pretrained("maya-research/maya2-native", max_seats=16)

# Generate Hindi audio
wav = tts.generate("नमस्ते, आपका स्वागत है।", lang="hi", voice="Ahana")
sf.write("output.wav", wav, 24000)

# Stream English audio
for pcm_chunk in tts.stream("Your verification code is 482910.", lang="en", voice="Siddhant", normalize=True):
    pass
```

### 2. Voice Cloning
```python
tts.register_voice("my_voice", ref_audio="sample.wav", ref_text="मेरे बैंक खाते का बैलेंस बताओ।", lang="hi")
cloned = tts.generate("வணக்கம், நீங்கள் எப்படி இருக்கிறீர்கள்?", lang="ta", voice="my_voice")
```

### 3. OpenAI-Compatible Server
```bash
python -m maya3.server --ckpt maya-research/maya2-native --host 0.0.0.0 --port 8080 --max-seats 64
```
