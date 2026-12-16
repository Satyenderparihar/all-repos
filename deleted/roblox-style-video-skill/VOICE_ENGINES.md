# VOICE_ENGINES.md — Multi-Platform TTS Formatting Standards (v2.3.0)

Always format the approved script natively for the user's chosen Voice AI Engine, and store API keys strictly inside `<project>/.env` (never in chat output or story files):

## 1. Google AI Studio (Gemini Flash TTS)
- **Style Box Cue:** Provide a 1-sentence director cue (e.g., `Fast-paced, energetic young storyteller, playful suspense, crisp dramatic pauses before twists`).
- **Inline Expression Tags:** Use angle-bracket tags ONLY: `<gasp>`, `<chuckle>`, `<sigh>`, `<breath>`, `<laugh>`. **NEVER** use `[brackets]` or `(parentheses)` — Gemini TTS reads them aloud.
- **Export:** `python3 scripts/studio_engine.py tts-format $PROJ/LINES.tsv --engine gemini --out $PROJ/build/tts_gemini.md`

## 2. ElevenLabs (v2 / v3) — Direct API (`scripts/elevenlabs.py`) or Web App
- **Direct API:** Reads `ELEVENLABS_API_KEY` from env or `<project>/.env`:
  ```bash
  python3 scripts/elevenlabs.py voices
  python3 scripts/elevenlabs.py tts $PROJ --voice <voice_id> --model eleven_multilingual_v2 --speed 1.08
  python3 scripts/bs.py align $PROJ --alignment build/el_alignment.json
  ```
- **Recommended Settings:** Stability `35%–45%` (expressive), Similarity `75%`, Style Exaggeration `25%–40%`, Speed `1.05x–1.10x`.
- **Pacing Cues:** Use em-dashes (`—`), ellipses (`...`), and exclamation marks for comedic snap; use `<break time="0.4s"/>` (v2/Flash) or `[pause]` (v3+) in TTS exports only.

## 3. Cartesia AI (Sonic — Direct API via `scripts/cartesia_tts.py`)
- **Direct API:** Reads `CARTESIA_API_KEY` from env or `<project>/.env` (free 20k chars/mo at `play.cartesia.ai`):
  ```bash
  python3 scripts/cartesia_tts.py voices
  python3 scripts/cartesia_tts.py tts $PROJ --voice anuj --lang hi --speed fast --emotion excited
  python3 scripts/bs.py align $PROJ --srt build/vo_words.srt
  ```
- **Built-In Presets:** `anuj` (Hindi/Hinglish narrator), `maya` / `neha` (expressive storytelling female), `rohan`, `dev`, `skylar` (English female), `mariana` (multilingual), `barbershop` (English male crisp), `british` (documentary).
- **Outputs:** `audio/vo.wav` + `build/cartesia_words.json` + exact word-level `build/vo_words.srt`.

## 4. ai33.pro / Fish Audio (`scripts/ai33_tts.py`)
- **Direct API:** Reads `AI33_API_KEY` & `AI33_VOICE_ID` from env or `<project>/.env`:
  ```bash
  python3 scripts/ai33_tts.py $PROJ --voice fishaudio_<id> --speed 1.05
  python3 scripts/bs.py align $PROJ --srt build/vo_words.srt
  ```

## 5. OpenAI TTS / Edge-TTS / Kokoro / Sarvam AI / PlayHT
- **Formatting:** Clean punctuation-driven narration with zero markup tags (`--engine sarvam`, `--engine edge`, or `--engine clean`) so non-SSML engines never read tags aloud.
- **Language Routing:** Recommend **Sarvam AI (Bulbul)**, **Cartesia Sonic (`anuj`/`maya`)**, or **Google AI Studio** for natural Hindi/Hinglish/Indic cadence; **Edge-TTS** (`en-US-AndrewMultilingualNeural` / `hi-IN-MadhurNeural`) for free unlimited batch testing.
