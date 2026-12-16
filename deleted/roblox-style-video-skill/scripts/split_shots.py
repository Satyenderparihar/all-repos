#!/usr/bin/env python3
"""Split every phrase-shot into ~0.6 s pieces at word boundaries (target ~140 shots).
Each extra piece gets a different view of the same moment; growth/shrink and walks continue across the cuts.
Usage: python3 scripts/split_shots.py <story.json in> <timing.json> <story.json out> [min_seconds]"""
import copy
import json
import sys

WIDER = {'extreme': 'close', 'close': 'medium', 'medium': 'full', 'cowboy': 'full', 'full': 'medium', 'wide': 'medium', 'establishing': 'full'}
SIDES = ['front-left', 'front-right', 'front', 'front-left']  # faces stay visible
MOVE_CYCLE = ['ref-push', 'ref-push-slow', 'ref-push-ramp', 'ref-push']


def lerp(a, b, k):
    return a + (b - a) * k


def lerpv(a, b, k):
    return [lerp(x, y, k) for x, y in zip(a, b)]


def alt_camera(cam, k, sh):
    c = copy.deepcopy(cam)
    on = c.get('on')
    move = c.get('move')
    if sh.get('set', 'studio') == 'studio':  # phone screen: crop on different parts of the screen
        c.update({'shot': 'close', 'look': [0, [2.6, 1.0, 1.8][k % 3], 0], 'move': MOVE_CYCLE[k % 4]})
        c.pop('from', None)
        return c
    is_actor = isinstance(on, str) and on not in ('crowd',) and on in (sh.get('cast') or {})
    if isinstance(move, list):
        c['move'] = 'ref-push-slow'
    elif move in ('ref-flight-rise', 'ref-elevate', 'ref-flyover', 'ref-truck', 'ref-tilt-up'):
        c['move'] = MOVE_CYCLE[k % 4]
    legs = (sh.get('cast') or {}).get(on, {}).get('legs', 1) if is_actor else 1
    if legs >= 20:  # sky-high giants: their head (and router) up in the sky
        c.update({'shot': ['close', 'medium'][k % 2], 'angle': ['eye', 'low'][k % 2], 'from': SIDES[k % 4], 'move': 'ref-push'})
        return c
    tall = legs >= 3
    if tall:  # very tall characters: whole-body views only, alternate low/high
        c.update({'shot': 'full', 'angle': ['low', 'high', 'eye'][k % 3], 'from': SIDES[k % 4]})
        return c
    if is_actor:
        cur = c.get('shot', 'full')
        c['shot'] = WIDER.get(cur, 'medium') if k % 2 else ('close' if cur in ('full', 'wide', 'establishing', 'cowboy') else WIDER.get(cur, 'full'))
        first_ln = (sh.get('lines') or [''])[0]
        ln_text = first_ln if isinstance(first_ln, str) else first_ln.get('text', '')
        c['from'] = SIDES[(k + len(ln_text)) % 4]
        c['angle'] = ['eye', 'low', 'high'][k % 3] if c.get('angle') != 'top' else 'top'
    else:
        c['angle'] = ['high', 'low', 'eye'][k % 3]
        c['from'] = SIDES[k % 4]
    return c


def split_cast(cast, k, n, dur_total, seg_dur):
    """Continue grow/shrink and walks across segments instead of restarting them."""
    out = copy.deepcopy(cast or {})
    for a in out.values():
        acts = a.get('do', [])
        legacts = [d for d in acts if d.get('do') in ('grow', 'shrink') and d.get('to') is not None]
        keep = [d for d in acts if d not in legacts]
        if legacts:
            base = a.get('legs', 1)
            spans = []
            for d in legacts:
                t0 = d.get('at', 0) if isinstance(d.get('at', 0), (int, float)) else 0
                dd = (dur_total - t0) if d.get('until') == 'end' else d.get('dur', dur_total - t0)
                spans.append((t0, max(dd, .01), d['to']))

            def L(t):  # same rule as the engine: each change starts from the current length
                v = base
                for t0, dd, to in spans:
                    if t >= t0:
                        v = lerp(v, to, min(1, (t - t0) / dd))
                return v

            a0, a1 = k * seg_dur, (k + 1) * seg_dur
            a['legs'] = round(L(a0), 4)
            if abs(L(a1) - L(a0)) > 1e-3:
                keep.append({'do': 'grow' if L(a1) > L(a0) else 'shrink', 'to': round(L(a1), 4), 'at': 0, 'until': 'end'})
        for i, d in enumerate(keep):
            if d.get('do') in ('walk', 'run', 'sneak', 'slide') and d.get('until') == 'end' and isinstance(d.get('to'), list) and isinstance(a.get('at'), list):
                A, B = a['at'], d['to']
                a['at'] = [round(v, 3) for v in lerpv(A, B, k / n)]
                keep[i] = dict(d, to=[round(v, 3) for v in lerpv(A, B, (k + 1) / n)])
        if acts:
            a['do'] = keep
    return out


def _synth_words_from_lines(lines):
    words = []
    for li, ln in enumerate(lines):
        toks = [t for t in str(ln.get('text', '')).replace('*', '').split() if t]
        if not toks:
            continue
        s0, s1 = float(ln['start']), float(ln['end'])
        dt = (s1 - s0) / len(toks)
        for k, tok in enumerate(toks):
            words.append({'w': tok, 'start': round(s0 + k * dt, 3), 'end': round(s0 + (k + 1) * dt, 3), 'line': li})
    return words


def main():
    argv = sys.argv[1:]
    if '-h' in argv or '--help' in argv or (len(argv) == 1 and argv[0] == 'help'):
        print(__doc__)
        return
    if len(argv) < 3:
        sys.exit(__doc__)
    src, timing, dst = argv[0], argv[1], argv[2]
    try:
        MIN = float(argv[3]) if len(argv) > 3 else 0.62
    except ValueError:
        sys.exit(f"Invalid min_seconds '{argv[3]}'. Expected a float like 0.62.")

    with open(src, encoding='utf8') as f:
        s = json.load(f)
    with open(timing, encoding='utf8') as f:
        T = json.load(f)

    lines = T.get('lines') or []
    words = T.get('words') or _synth_words_from_lines(lines)

    out = []
    line_offset = 0
    for sh in s.get('shots', []):
        sh_lines = sh.get('lines') or []
        n_lines = len(sh_lines)
        if n_lines == 0:
            out.append(copy.deepcopy(sh))
            continue
        first_li = line_offset
        last_li = line_offset + n_lines - 1
        line_idxs = set(range(first_li, last_li + 1))
        line_offset += n_lines
        if first_li >= len(lines):
            out.append(copy.deepcopy(sh))
            continue
        end_idx = min(last_li, len(lines) - 1)
        start = lines[first_li]['start']
        end = lines[end_idx + 1]['start'] if end_idx + 1 < len(lines) else T.get('total', lines[end_idx]['end'])
        ws = [w for w in words if w.get('line') in line_idxs]
        if not ws:
            out.append(copy.deepcopy(sh))
            continue
        groups, cur = [], []
        for j, w in enumerate(ws):
            cur.append(w)
            rest = ws[j + 1:]
            if rest and (rest[0]['start'] - cur[0]['start']) >= MIN and (end - rest[0]['start']) >= MIN * .8:
                groups.append(cur)
                cur = []
        if cur:
            groups.append(cur)
        n = len(groups)
        dur = max(0.01, end - start)
        for k, g in enumerate(groups):
            x = copy.deepcopy(sh)
            x['lines'] = [' '.join(w['w'] for w in g)]
            if n > 1:
                x['cast'] = split_cast(sh.get('cast'), k, n, dur, dur / n) if sh.get('cast') else sh.get('cast')
                if k > 0:
                    x['camera'] = alt_camera(sh.get('camera', {}), k, sh)
                    x.pop('in', None)
            out.append(x)

    s['shots'] = out
    with open(dst, 'w', encoding='utf8') as f:
        json.dump(s, f, indent=1, ensure_ascii=False)
    print(len(out), 'shots')


if __name__ == '__main__':
    main()
