"""Extra sounds for stretch/shrink stories: stretch, shrink, swipe, step_big. Run: python scripts/sfx_extra.py [out_dir]"""
import os, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sfx_synth import SR, t, env, svf_bp, onepole_lp, norm, reverb, pad, noise, sweep, whoosh

def write(path, x):
    x = np.clip(x, -1, 1); d = (x * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())

def stretch(d=.75, up=True):
    # rubbery boing-like glide: detuned saw pair with wobble, filtered
    n = int(SR * d); k = np.linspace(0, 1, n)
    f = (140 + 520 * k ** 1.4) if up else (660 - 520 * k ** .8)
    wob = 1 + .035 * np.sin(2 * np.pi * 9 * k * d)
    ph1 = 2 * np.pi * np.cumsum(f * wob) / SR; ph2 = 2 * np.pi * np.cumsum(f * wob * 1.012) / SR
    y = (np.sin(ph1) + .55 * np.sin(2 * ph1) + .5 * np.sin(ph2)) / 2
    y = onepole_lp(y, 2600) * np.sin(np.pi * np.clip(k * 1.05, 0, 1)) ** .8
    return norm(reverb(y, .18, .6), .8)

def swipe(d=.16):
    n = int(SR * d); k = np.linspace(0, 1, n); x = noise(d)
    y = svf_bp(x, 1800 + 4200 * k, 2.0) * (np.sin(np.pi * k) ** 2)
    tick = np.zeros(n); tick[:220] = np.sin(2 * np.pi * 2400 * np.arange(220) / SR) * np.exp(-np.arange(220) / 40)
    return norm(y + .35 * tick, .6)

def step_big(d=.55):
    n = int(SR * d); k = np.arange(n) / SR
    body = np.sin(2 * np.pi * (70 - 30 * np.clip(k / .2, 0, 1)) * k) * np.exp(-k * 9)
    crunch = onepole_lp(noise(d), 900) * np.exp(-k * 22) * .6
    return norm(reverb(body + crunch, .22, .9), .9)

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'sfx')
os.makedirs(out, exist_ok=True)
write(os.path.join(out, 'stretch.wav'), pad(stretch(up=True)))
write(os.path.join(out, 'shrink.wav'), pad(stretch(.6, up=False)))
for i in range(1, 4): np.random.seed(i); write(os.path.join(out, f'swipe_{i}.wav'), pad(swipe(.14 + .02 * i)))
write(os.path.join(out, 'step_big.wav'), pad(step_big()))
print('wrote stretch, shrink, swipe_1..3, step_big ->', os.path.abspath(out))
