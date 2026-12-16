#!/usr/bin/env python3
"""Small helpers for reel_cover.py: subject cut-out (rembg if installed, else face-aware GrabCut), head finder, blends."""
import os

try:
    import cv2
except ImportError:
    try:
        import cv2_shim as cv2
    except ImportError:
        import scripts.cv2_shim as cv2
import numpy as np
from PIL import Image

_SESSIONS = {}


def _rembg_mask(rgb, model):
    from rembg import new_session, remove  # noqa: raises ImportError if missing
    if model not in _SESSIONS:
        _SESSIONS[model] = new_session(model)
    out = remove(Image.fromarray(rgb), session=_SESSIONS[model], only_mask=True)
    return np.asarray(out.convert("L")).astype(np.float32) / 255.0


def _grabcut_mask(bgr):
    h, w = bgr.shape[:2]
    casc = cv2.CascadeClassifier(os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml"))
    faces = casc.detectMultiScale(cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY), 1.1, 5, minSize=(w // 14, w // 14))
    if len(faces) == 0:
        raise SystemExit("no face found and no AI engine installed. Run: pip install rembg onnxruntime  "
                         "(or cut the subject out in Canva / remove.bg and pass that mask with --mask)")
    fx, fy, fw, fh = max(faces, key=lambda f: f[2] * f[3])
    x0, x1 = max(0, fx - int(fw * 0.9)), min(w, fx + fw + int(fw * 0.7))
    y0 = max(0, fy - int(fh * 0.75))
    m = np.full((h, w), cv2.GC_BGD, np.uint8)
    m[y0:h, x0:x1] = cv2.GC_PR_BGD
    m[max(0, fy - int(fh * 0.55)):h, max(0, fx - int(fw * 0.35)):min(w, fx + fw + int(fw * 0.35))] = cv2.GC_PR_FGD
    m[fy + int(fh * 0.15):fy + int(fh * 0.85), fx + int(fw * 0.15):fx + int(fw * 0.85)] = cv2.GC_FGD
    m[min(h - 1, fy + fh + 40):h, max(0, fx - 20):min(w, fx + fw + 20)] = cv2.GC_FGD
    sw, sh = max(320, w // 2), max(180, h // 2)
    small, ms = cv2.resize(bgr, (sw, sh)), cv2.resize(m, (sw, sh), interpolation=cv2.INTER_NEAREST)
    cv2.grabCut(small, ms, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    out = np.where((ms == cv2.GC_FGD) | (ms == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    out = cv2.resize(out, (w, h), interpolation=cv2.INTER_LINEAR)
    return cv2.GaussianBlur(out, (0, 0), 2).astype(np.float32) / 255.0


def _guided(guide, src, r, eps):
    """Edge-snapping guided filter (He et al.) built from box filters; no opencv-contrib needed."""
    k = (2 * r + 1, 2 * r + 1)
    mean = lambda a: cv2.boxFilter(a, -1, k)  # noqa: E731
    mi, mp = mean(guide), mean(src)
    cov = mean(guide * src) - mi * mp
    var = mean(guide * guide) - mi * mi
    a = cov / (var + eps)
    b = mp - a * mi
    return mean(a) * guide + mean(b)


def refine(mask, rgb, strength=1.0):
    """Keep the main subject, fill holes, snap to photo edges, crisp curve, 1px feather."""
    h, w = mask.shape
    m = (mask > 0.5).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m, 8)
    if n > 1:
        areas = stats[1:, cv2.CC_STAT_AREA]
        keep = [i + 1 for i, a in enumerate(areas) if a >= 0.12 * areas.max()]
        m = np.isin(lab, keep).astype(np.uint8)
    inv = (1 - m).astype(np.uint8)  # fill holes smaller than 1.5% of the frame
    n, lab, stats, _ = cv2.connectedComponentsWithStats(inv, 4)
    for i in range(1, n):
        x, y, bw, bh, a = stats[i]
        touches = x == 0 or y == 0 or x + bw >= w or y + bh >= h
        if not touches and a < 0.015 * w * h:
            m[lab == i] = 1
    soft = np.maximum(mask * m, cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.5) * m)
    guide = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255.0
    g = _guided(guide, soft.astype(np.float32), max(3, round(w * 0.0035 * strength)), 2e-3)
    g = np.clip(g, 0, 1)
    g = np.clip((g - 0.42) / 0.30, 0, 1)  # crisp curve: removes the soft fringe that causes halos
    g = g * g * (3 - 2 * g)
    return cv2.GaussianBlur(g, (0, 0), max(0.6, w / 2400)).clip(0, 1)


def make_mask(img, model="auto", quiet=False):
    """img: PIL RGB image. Returns float32 mask 0..1 (1 = subject), same size."""
    rgb = np.asarray(img.convert("RGB"))
    h, w = rgb.shape[:2]
    work = rgb
    if max(h, w) > 2000:  # AI engines work at low res anyway; keep it fast, then upsample
        s = 2000 / max(h, w)
        work = cv2.resize(rgb, (round(w * s), round(h * s)), interpolation=cv2.INTER_AREA)
    engine, raw = None, None
    if model != "grabcut":
        try:
            raw = _rembg_mask(work, "u2net_human_seg" if model == "auto" else model)
            engine = "rembg"
        except ImportError:
            if not quiet:
                print("note: rembg not installed, using GrabCut (weaker). Better: pip install rembg onnxruntime")
        except Exception as e:  # model download blocked, offline, etc.
            if not quiet:
                print(f"note: rembg failed ({type(e).__name__}), using GrabCut")
    if raw is None:
        raw = _grabcut_mask(cv2.cvtColor(work, cv2.COLOR_RGB2BGR))
        engine = "grabcut"
    if raw.shape != (h, w):
        raw = cv2.resize(raw, (w, h), interpolation=cv2.INTER_CUBIC).clip(0, 1)
    out = refine(raw, rgb)
    cover_pct = float(out.mean()) * 100
    if not quiet:
        print(f"mask engine: {engine}; subject covers {cover_pct:.0f}% of the frame")
        if cover_pct < 6:
            print("WARN: subject is tiny. Text-behind works best when the subject fills 25-60% of the frame.")
        if cover_pct > 75:
            print("WARN: subject fills almost everything, so the text would be hidden. Use a smaller subject or --style box.")
    return out




def ell(r):
    r = max(1, int(r))
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def screen(base, layer_rgb, alpha):
    lay = np.asarray(layer_rgb, np.float32)
    a = alpha[..., None] if alpha.ndim == 2 else alpha
    return 1 - (1 - base) * (1 - lay * a)


def has_dev(t):
    return any("\u0900" <= c <= "\u097f" for c in t)


def vgrad_fill(shape, y0, y1, c_top, c_bot):
    h, w = shape
    t = np.clip((np.arange(h) - y0) / max(1, y1 - y0), 0, 1)[:, None, None]
    col = np.array(c_top, np.float32) * (1 - t) + np.array(c_bot, np.float32) * t
    return np.broadcast_to(col, (h, w, 3))


def head_info(subj):
    """(center x, width) of the head: widest row before the neck narrows. None if unclear."""
    h, w = subj.shape
    rows = np.nonzero(subj.max(1) > 0.5)[0]
    if len(rows) < 20:
        return None
    y0, y1 = int(rows[0]), int(rows[-1])
    prof = []
    for fr in np.linspace(0.02, 0.5, 49):
        cols = np.nonzero(subj[min(h - 1, y0 + int((y1 - y0) * fr))] > 0.5)[0]
        prof.append(((cols[0] + cols[-1]) / 2, cols[-1] - cols[0]) if len(cols) else (w / 2, 0))
    widths = [p[1] for p in prof]
    best_i = 0
    for i, wd in enumerate(widths):
        if wd > widths[best_i]:
            best_i = i
        if wd < 0.9 * widths[best_i] and i > best_i + 2:
            break
    return prof[best_i][0], max(40, widths[best_i])
