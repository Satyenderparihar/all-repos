#!/usr/bin/env python3
"""Voice-over through ai33.pro (OpenSpeaker): Fish Audio, ElevenLabs, Minimax, Edge, Kokoro, Vbee or cloned voices.

  python scripts/ai33_tts.py <project> [--voice fishaudio_xxx] [--speed 1]

Reads AI33_API_KEY (and AI33_VOICE_ID) from the environment or from <project>/.env. The key is never printed.
Steps: submit the story's lines -> poll the task -> download audio/vo.mp3 + word transcript ->
rewrite each story line with the words actually spoken ("10 cm" -> "ten centimeters") so captions match ->
write build/vo_words.srt (one word per cue). Then run:  python scripts/bs.py align <project> --srt build/vo_words.srt
"""
import json, os, re, sys, time, uuid, difflib, urllib.request

API = 'https://api.ai33.pro'
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36', 'Accept': '*/*'}

def args_of(argv):
    pos, opt, i = [], {}, 0
    while i < len(argv):
        a = argv[i]
        if a.startswith('--'):
            if '=' in a:
                k, v = a[2:].split('=', 1); opt[k] = v
            else:
                k = a[2:]
                if i + 1 < len(argv) and not argv[i + 1].startswith('-'): opt[k] = argv[i + 1]; i += 1
                else: opt[k] = True
        elif a == '-h':
            opt['help'] = True
        else: pos.append(a)
        i += 1
    return pos, opt

def load_env(proj):
    p = os.path.join(proj, '.env')
    if os.path.exists(p):
        with open(p, encoding='utf8') as f:
            for line in f:
                s = line.strip()
                if '=' in s and not s.startswith('#'):
                    k, v = s.split('=', 1); k = k.strip(); v = v.strip().strip('"').strip("'")
                    if k: os.environ.setdefault(k, v)

def call(path, key, data=None, ctype=None):
    h = {'xi-api-key': key}; h.update({'Content-Type': ctype} if ctype else {'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(urllib.request.Request(API + path, data=data, method='POST' if data else 'GET', headers=h), timeout=60))

def main():
    argv = sys.argv[1:]
    if not argv or '-h' in argv or '--help' in argv or argv[0] == 'help':
        print(__doc__); return
    pos, opt = args_of(argv)
    if opt.get('help') or not pos:
        print(__doc__); return
    proj = os.path.abspath(pos[0])
    load_env(proj)
    key = (opt.get('key') if isinstance(opt.get('key'), str) else None) or os.environ.get('AI33_API_KEY')
    if not key: sys.exit('Set AI33_API_KEY (environment or <project>/.env).')
    voice = (opt.get('voice') if isinstance(opt.get('voice'), str) else None) or os.environ.get('AI33_VOICE_ID') or sys.exit('Pass --voice or set AI33_VOICE_ID (with its provider prefix, e.g. fishaudio_...).')
    sp = os.path.join(proj, 'story.json')
    with open(sp, encoding='utf8') as fh: s = json.load(fh)
    lines = [(i, k, l if isinstance(l, str) else l['text']) for i, sh in enumerate(s['shots']) for k, l in enumerate(sh.get('lines', []))]
    text = ' '.join(t for _, _, t in lines).replace('*', '')
    os.makedirs(os.path.join(proj, 'build'), exist_ok=True); os.makedirs(os.path.join(proj, 'audio'), exist_ok=True)
    print('credits before:', call('/v1/credits', key).get('credits'), '| characters:', len(text))
    b = uuid.uuid4().hex; fields = [('text', text), ('voice_id', voice), ('speed', str(opt.get('speed', '1'))), ('with_transcript', 'true'), ('file_name', 'vo')]
    body = (''.join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n' for k, v in fields) + f'--{b}--\r\n').encode('utf8')
    tid = call('/v3/text-to-speech', key, body, f'multipart/form-data; boundary={b}')['task_id']
    for _ in range(240):
        time.sleep(5); t = call(f'/v1/task/{tid}', key)
        if t.get('status') in ('done', 'error'): break
    if t.get('status') != 'done': sys.exit(f'TTS failed: {t.get("status")} {t.get("error_message")}')
    with open(os.path.join(proj, 'build', 'tts_task.json'), 'w', encoding='utf8') as fh: json.dump(t, fh, indent=1)
    m = t['metadata']; print('credit cost:', t.get('credit_cost'))
    for url, path in [(m['audio_url'], 'audio/vo.mp3'), (m.get('json_url'), 'build/tts_transcript.json')]:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(os.path.join(proj, path), 'wb') as f: f.write(r.read())
    with open(os.path.join(proj, 'build', 'tts_transcript.json'), encoding='utf8') as fh:
        W = [w for w in json.load(fh)[0]['words'] if w['type'] == 'word']
    # rewrite story lines with the spoken words (keeps shot + line boundaries)
    norm = lambda x: re.sub(r"[\s.,!?।॥…\"'“”‘’()\[\]{}—–\-_:;]+", '', (x or '').lower())
    st = [(idx, tok) for idx, (_, _, txt) in enumerate(lines) for tok in txt.replace('*', '').split()]
    a, bb = [norm(x) for _, x in st], [norm(w['text']) for w in W]; owner = [None] * len(W)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, bb, autojunk=False).get_opcodes():
        for j in range(j1, j2): owner[j] = st[min(i1 + min(j - j1, max(0, i2 - i1 - 1)) if i2 > i1 else max(0, i1 - 1), len(st) - 1)][0]
    for j in range(len(owner)):
        if owner[j] is None: owner[j] = owner[j - 1] if j else 0
    spoken = {}
    for j, w in enumerate(W): spoken.setdefault(owner[j], []).append(w['text'])
    changed = 0
    for idx, (si, ki, txt) in enumerate(lines):
        new = ' '.join(spoken.get(idx, []))
        if new and new != txt.replace('*', ''):
            orig = s['shots'][si]['lines'][ki]
            if isinstance(orig, dict): orig['text'] = new
            else: s['shots'][si]['lines'][ki] = new
            changed += 1
    with open(sp, 'w', encoding='utf8') as fh: json.dump(s, fh, indent=1, ensure_ascii=False)
    def srt_t(x):
        ms = max(0, int(round(float(x) * 1000))); sec, ms = divmod(ms, 1000); mn, sec = divmod(sec, 60); hr, mn = divmod(mn, 60)
        return f'{hr:02d}:{mn:02d}:{sec:02d},{ms:03d}'
    with open(os.path.join(proj, 'build', 'vo_words.srt'), 'w', encoding='utf8') as fh:
        fh.write('\n'.join(f'{k+1}\n{srt_t(w["start"])} --> {srt_t(w["end"])}\n{w["text"]}\n' for k, w in enumerate(W)))
    print(f'audio/vo.mp3 + build/vo_words.srt written; {changed} line(s) rewritten to the spoken words.')
    print('next: python scripts/bs.py align', pos[0], '--srt build/vo_words.srt')

if __name__ == '__main__': main()
