#!/usr/bin/env python3
"""Optional Cartesia AI (Sonic) voice-over helper (stdlib + numpy/wave).
The key is read from $CARTESIA_API_KEY, <project>/.env, or --key. It is never printed or logged.

  cartesia_tts.py voices [project]                            list built-in presets (+ /voices if key is set)
  cartesia_tts.py tts <project> [--voice anuj] [--lang en|hi] [--speed normal|fast|1.08]
                      [--emotion calm|excited|...] [--model sonic-3] [--key ...]
                                                              -> audio/vo.wav + build/cartesia_words.json + build/vo_words.srt
Then run:  python3 scripts/bs.py align <project> --srt build/vo_words.srt
"""
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request
import wave

API_BASE = os.environ.get('CARTESIA_API_BASE', 'https://api.cartesia.ai').rstrip('/')
API_VERSION = '2024-06-10'
SR = 44100

POPULAR_VOICES = {
    'anuj': '7e8cb11d-37af-476b-ab8f-25da99b18644',
    'maya': '47f3bbb1-e98f-4e0c-92c5-5f0325e1e206',
    'neha': '47f3bbb1-e98f-4e0c-92c5-5f0325e1e206',
    'rohan': '4877b818-c7fe-4c89-b1cf-eadf8e23da72',
    'dev': '910fb75e-1d20-4840-ac63-ac6b26a71bdc',
    'skylar': 'db6b0ed5-d5d3-463d-ae85-518a07d3c2b4',
    'mariana': 'ae823354-f9be-4aef-8543-f569644136b4',
    'barbershop': 'a0e99841-438c-4a64-b679-ae501e7d6091',
    'british': '79a125e8-cd45-4c13-8a67-188112f4dd22',
}

VOICE_NOTES = {
    'anuj': 'Hindi/Hinglish Narrator (energetic storytelling)',
    'maya': 'Hindi/English Expressive Storytelling Female (alias of neha)',
    'neha': 'Hindi Female (clear expressive narration)',
    'rohan': 'Hindi Male Steady',
    'dev': 'Hindi Male Friendly',
    'skylar': 'English Female',
    'mariana': 'Multilingual Female',
    'barbershop': 'English Male Crisp',
    'british': 'British Documentary',
}

EMOTION_MAP = {
    'neutral': [],
    'calm': ['curiosity:low', 'positivity:low'],
    'content': ['positivity:high'],
    'excited': ['surprise:high', 'positivity:high'],
    'sad': ['sadness:high'],
    'angry': ['anger:high'],
    'curious': ['curiosity:high'],
    'dramatic': ['surprise:high'],
    'urgent': ['anger:medium', 'surprise:medium'],
}


def args_of(argv):
    pos, opt, i = [], {}, 0
    while i < len(argv):
        a = argv[i]
        if a.startswith('--'):
            if '=' in a:
                k, v = a[2:].split('=', 1)
                opt[k] = v
            else:
                k = a[2:]
                if i + 1 < len(argv) and not argv[i + 1].startswith('-'):
                    opt[k] = argv[i + 1]
                    i += 1
                else:
                    opt[k] = True
        elif a == '-h':
            opt['help'] = True
        else:
            pos.append(a)
        i += 1
    return pos, opt


def load_env(proj):
    p = os.path.join(proj, '.env')
    if os.path.isfile(p):
        with open(p, encoding='utf-8') as f:
            for line in f:
                s = line.strip()
                if '=' in s and not s.startswith('#'):
                    k, v = s.split('=', 1)
                    k = k.strip()
                    v = v.strip().strip('"').strip("'")
                    if k:
                        os.environ.setdefault(k, v)


def get_key(opt):
    v = opt.get('key')
    k = v if isinstance(v, str) and v.strip() else os.environ.get('CARTESIA_API_KEY', '')
    return k.strip()


def sanitize_err(msg, api_key):
    s = str(msg)
    return s.replace(api_key, '***') if api_key else s


def api_headers(api_key, extra=None):
    h = {
        'X-API-Key': api_key,
        'Cartesia-Version': API_VERSION,
    }
    if extra:
        h.update(extra)
    return h


def resolve_voice_id(name_or_id, api_key=''):
    raw = (name_or_id or 'anuj').strip()
    low = raw.lower()
    if low in POPULAR_VOICES:
        return POPULAR_VOICES[low]
    if len(raw) == 36 and raw.count('-') == 4:
        return raw
    if api_key:
        try:
            req = urllib.request.Request(f'{API_BASE}/voices', headers=api_headers(api_key))
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode('utf-8'))
            voices = data if isinstance(data, list) else data.get('data', [])
            for v in voices:
                if low in str(v.get('name', '')).lower():
                    return v.get('id')
        except Exception:
            pass
    sys.exit(f"Unknown Cartesia voice '{raw}'. Run `cartesia_tts.py voices` to list presets or pass a 36-char UUID.")


def resolve_emotions(emotion):
    if not emotion or not isinstance(emotion, str):
        return []
    out = []
    for part in emotion.split(','):
        em = part.strip().lower()
        if not em:
            continue
        if em in EMOTION_MAP:
            out.extend(EMOTION_MAP[em])
        elif ':' in em:
            out.append(em)
    return out


def resolve_speed(speed):
    if speed is None or speed is True:
        return None
    s = str(speed).strip().lower()
    if not s or s == 'normal':
        return None
    if s in ('slowest', 'slow', 'fast', 'fastest'):
        return s
    try:
        val = float(s)
    except ValueError:
        sys.exit(f"Invalid --speed '{speed}'. Use slowest|slow|normal|fast|fastest or a multiplier like 1.08.")
    if abs(val - 1.0) < 0.02:
        return None
    if -1.0 <= val < 0.5:
        return round(val, 3)
    return round(max(-1.0, min(1.0, (val - 1.0) / 0.5)), 3)


def story_chunks(proj, max_chars=3500):
    sp = os.path.join(proj, 'story.json')
    if not os.path.isfile(sp):
        sys.exit(f'story.json not found in {proj}')
    with open(sp, encoding='utf-8') as f:
        st = json.load(f)
    shot_texts = []
    for sh in st.get('shots', []):
        parts = []
        for ln in sh.get('lines', []):
            raw = ln if isinstance(ln, str) else ln.get('text', '')
            txt = re.sub(r'\s+', ' ', str(raw).replace('*', '')).strip()
            if txt:
                parts.append(txt)
        if parts:
            shot_texts.append(' '.join(parts))
    if not shot_texts:
        sys.exit('story.json has no spoken lines')
    chunks, cur = [], ''
    for seg in shot_texts:
        cand = f'{cur} {seg}'.strip() if cur else seg
        if cur and len(cand) > max_chars:
            chunks.append(cur)
            cur = seg
        else:
            cur = cand
    if cur:
        chunks.append(cur)
    return chunks


def synth_sse(text, voice_id, lang, speed_val, emotions, api_key, model='sonic-3', sr=SR):
    try:
        import numpy as np
    except ImportError:
        sys.exit('numpy is required: pip install numpy')

    vd = {'mode': 'id', 'id': voice_id}
    controls = {}
    if emotions:
        controls['emotion'] = emotions
    if speed_val is not None:
        controls['speed'] = speed_val
    if controls:
        vd['__experimental_controls'] = controls

    payload = {
        'model_id': model,
        'transcript': text.strip(),
        'voice': vd,
        'language': lang,
        'output_format': {
            'container': 'raw',
            'encoding': 'pcm_f32le',
            'sample_rate': sr,
        },
        'add_timestamps': True,
    }
    req = urllib.request.Request(
        f'{API_BASE}/tts/sse',
        data=json.dumps(payload).encode('utf-8'),
        headers=api_headers(api_key, {'Content-Type': 'application/json', 'Accept': 'text/event-stream'}),
        method='POST',
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            raw = resp.read().decode('utf-8')
    except urllib.error.HTTPError as e:
        body = sanitize_err(e.read()[:400].decode('utf-8', errors='ignore'), api_key)
        sys.exit(f'Cartesia API error {e.code}: {body}')
    except urllib.error.URLError as e:
        sys.exit(f'Cannot reach {API_BASE} ({sanitize_err(e.reason, api_key)}).')

    audio_bytes = bytearray()
    words = []
    for line in raw.splitlines():
        if not line.startswith('data:'):
            continue
        data_str = line[5:].strip()
        if not data_str or data_str == '[DONE]':
            continue
        ev = json.loads(data_str)
        if ev.get('type') == 'error' or ev.get('error'):
            sys.exit(f"Cartesia SSE error: {sanitize_err(ev.get('error') or ev, api_key)}")
        if ev.get('data'):
            audio_bytes.extend(base64.b64decode(ev['data']))
        wt = ev.get('word_timestamps')
        if isinstance(wt, dict) and wt.get('words'):
            for w, s0, s1 in zip(wt.get('words', []), wt.get('start', []), wt.get('end', [])):
                words.append((str(w), float(s0), float(s1)))

    rem = len(audio_bytes) % 4
    if rem:
        audio_bytes = audio_bytes[:-rem]
    samples = np.frombuffer(bytes(audio_bytes), dtype='<f4').copy() if audio_bytes else np.zeros(0, dtype=np.float32)
    return samples, words


def srt_time(sec):
    ms = max(0, int(round(float(sec) * 1000)))
    s, ms = divmod(ms, 1000)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'


def cmd_voices(pos, opt):
    if pos:
        load_env(os.path.abspath(pos[0]))
    print('Built-in Cartesia voice presets:')
    for name, vid in POPULAR_VOICES.items():
        print(f'  {name:<11} {vid}  ({VOICE_NOTES.get(name, "")})')

    api_key = get_key(opt)
    if not api_key:
        print('\n(Set CARTESIA_API_KEY or pass --key to also list custom/account voices from /voices.)')
        return

    req = urllib.request.Request(f'{API_BASE}/voices', headers=api_headers(api_key))
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode('utf-8'))
        voices = data if isinstance(data, list) else data.get('data', [])
        print(f'\nAccount voices from {API_BASE}/voices ({len(voices)}):')
        for v in voices:
            print(f"  {v.get('id', '')}  {v.get('name', '')}  ({v.get('language', '')})")
    except urllib.error.HTTPError as e:
        body = sanitize_err(e.read()[:300].decode('utf-8', errors='ignore'), api_key)
        print(f'\n[WARN] Cartesia /voices returned HTTP {e.code}: {body}', file=sys.stderr)
    except urllib.error.URLError as e:
        print(f'\n[WARN] Cannot reach {API_BASE}/voices ({sanitize_err(e.reason, api_key)})', file=sys.stderr)


def cmd_tts(pos, opt):
    if not pos:
        sys.exit('Usage: cartesia_tts.py tts <project> [--voice anuj] [--lang en] [--speed normal] [--emotion ...] [--model sonic-3]')
    try:
        import numpy as np
    except ImportError:
        sys.exit('numpy is required: pip install numpy')

    proj = os.path.abspath(pos[0])
    load_env(proj)
    api_key = get_key(opt)
    if not api_key:
        sys.exit('Set CARTESIA_API_KEY (environment or <project>/.env) or pass --key. Get a free key at https://play.cartesia.ai')

    voice_arg = str(opt.get('voice') or 'anuj')
    lang = str(opt.get('lang') or 'en').strip()
    model = str(opt.get('model') or 'sonic-3').strip()
    speed_val = resolve_speed(opt.get('speed'))
    emotions = resolve_emotions(opt.get('emotion') if isinstance(opt.get('emotion'), str) else '')
    voice_id = resolve_voice_id(voice_arg, api_key)

    chunks = story_chunks(proj)
    all_audio = []
    all_words = []
    cursor = 0.0
    for idx, chunk in enumerate(chunks):
        samples, words = synth_sse(chunk, voice_id, lang, speed_val, emotions, api_key, model=model, sr=SR)
        all_audio.append(samples)
        for w, s0, s1 in words:
            w_clean = w.strip()
            if not w_clean:
                continue
            all_words.append({
                'w': w_clean,
                'start': round(cursor + s0, 3),
                'end': round(cursor + max(s1, s0 + 0.02), 3),
            })
        cursor += len(samples) / SR
        if idx + 1 < len(chunks):
            pause = np.zeros(int(0.15 * SR), dtype=np.float32)
            all_audio.append(pause)
            cursor += 0.15

    merged = np.concatenate(all_audio) if all_audio else np.zeros(0, dtype=np.float32)
    merged = np.clip(merged, -1.0, 1.0)
    os.makedirs(os.path.join(proj, 'audio'), exist_ok=True)
    os.makedirs(os.path.join(proj, 'build'), exist_ok=True)

    wav_path = os.path.join(proj, 'audio', 'vo.wav')
    with wave.open(wav_path, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((merged * 32767.0).astype('<i2').tobytes())

    words_json_path = os.path.join(proj, 'build', 'cartesia_words.json')
    with open(words_json_path, 'w', encoding='utf-8') as f:
        json.dump({
            'source': 'cartesia',
            'model': model,
            'voice': voice_arg,
            'voice_id': voice_id,
            'language': lang,
            'duration': round(len(merged) / SR, 3),
            'words': all_words,
        }, f, indent=1, ensure_ascii=False)

    srt_path = os.path.join(proj, 'build', 'vo_words.srt')
    srt_blocks = [
        f"{k + 1}\n{srt_time(w['start'])} --> {srt_time(w['end'])}\n{w['w']}\n"
        for k, w in enumerate(all_words)
    ]
    with open(srt_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(srt_blocks))

    print(f'wrote audio/vo.wav ({len(merged) / SR:.2f}s), build/cartesia_words.json ({len(all_words)} words), build/vo_words.srt')
    print(f'next: python3 scripts/bs.py align {pos[0]} --srt build/vo_words.srt')


def main():
    argv = sys.argv[1:]
    if not argv or '-h' in argv or '--help' in argv or argv[0] == 'help':
        print(__doc__)
        return
    cmd = argv[0]
    pos, opt = args_of(argv[1:])
    if opt.get('help'):
        print(__doc__)
        return
    if cmd == 'voices':
        cmd_voices(pos, opt)
    elif cmd == 'tts':
        cmd_tts(pos, opt)
    else:
        sys.exit(f"Unknown command '{cmd}'. Run `cartesia_tts.py --help` for usage.")


if __name__ == '__main__':
    main()
