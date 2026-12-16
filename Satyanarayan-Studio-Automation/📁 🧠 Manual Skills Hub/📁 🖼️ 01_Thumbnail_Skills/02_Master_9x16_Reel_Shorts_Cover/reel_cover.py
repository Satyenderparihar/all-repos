#!/usr/bin/env python3
"""v6 Reel / Shorts cover maker (9:16) from the user's own photo. Local, exact spelling, face untouched.

  python3 scripts/reel_cover.py me.jpg cover.png --text "UPSCALE BLURRY IMAGES TO 4K" --keyword 4K --mood tech
  python3 scripts/reel_cover.py me.jpg cover.png --text "AI SE 4K PHOTO" --keyword 4K --bg-image office.jpg
  python3 scripts/reel_cover.py me.jpg cover.png --text "..." --object phone.png --object-pos 0.74,0.66,0.30

What it does (same recipe as the REEL COVER PROMPT in references/reel-cover.md):
  crop to waist / mid-chest 9:16 -> remove background (rembg cut-out) -> cinematic softly blurred background
  (mood palette, or your own --bg-image blurred) -> glow behind the head + light vignette -> optional object in hand
  (--object PNG with transparent background, slightly glowing, foreground) -> 3-6 word bold text, keyword in yellow,
  rest white -> safe-zone preview (<out>_safe.png: feed UI zones and the 3:4 profile-grid crop).
The face is never retouched: only the background, light and text change.
"""
import argparse
import random
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reel_helpers as E  # noqa: E402

MOODS = {  # base top, base bottom, accent
    "tech": ("#050B1F", "#0B2A6B", "#2D7BFF"),
    "money": ("#06120A", "#0E3B1F", "#FFC63A"),
    "fitness": ("#120505", "#4A0A0A", "#FF4A1F"),
    "edu": ("#0A0A1A", "#2A1A6B", "#A66BFF"),
    "food": ("#1A0C04", "#5A2A06", "#FFB02E"),
    "creator": ("#0A0A12", "#3A0A4A", "#FF3EC8"),
    "dark": ("#050505", "#1B1B1F", "#8FA3FF"),
}


def rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255


def make_bg(w, h, mood, seed=5):
    c1, c2, acc = (rgb(c) for c in MOODS[mood])
    t = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    bg = c1 * (1 - t) + c2 * t
    bg = np.broadcast_to(bg, (h, w, 3)).copy()
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    rnd = random.Random(seed)
    for _ in range(3):  # soft colored light pools
        cx, cy, r = rnd.uniform(0.1, 0.9) * w, rnd.uniform(0.15, 0.85) * h, rnd.uniform(0.35, 0.6) * w
        a = np.clip(1 - np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r, 0, 1) ** 2 * 0.28
        bg = 1 - (1 - bg) * (1 - acc * a[..., None])
    bok = np.zeros((h, w), np.float32)  # bokeh discs, blurred = "cinematic office/studio" feel
    for _ in range(16):
        cv2.circle(bok, (int(rnd.uniform(0, w)), int(rnd.uniform(0, h * 0.8))), int(rnd.uniform(0.03, 0.11) * w), rnd.uniform(0.25, 0.6), -1, cv2.LINE_AA)
    bok = cv2.GaussianBlur(bok, (0, 0), w * 0.012)
    return np.clip(1 - (1 - bg) * (1 - (acc * 0.8 + 0.2)[None, None] * bok[..., None] * 0.35), 0, 1)


def photo_bg(path, w, h):
    im = Image.open(path).convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    a = np.asarray(im.crop((l, t, l + w, t + h))).astype(np.float32) / 255
    a = cv2.GaussianBlur(a, (0, 0), w * 0.018) * 0.75  # soft blur + darken so the person pops
    return a


def frame_crop(img, mask, frame="chest"):
    """9:16 crop window: head near the top, down to mid-chest (frame=chest) or waist (frame=waist)."""
    W, H = img.size
    head = E.head_info(mask)
    rows = np.nonzero(mask.max(1) > 0.5)[0]
    top_s = int(rows[0]) if len(rows) else 0
    bot_s = int(rows[-1]) if len(rows) else H
    hcx, hw = head if head else (W / 2, W * 0.2)
    k = {"chest": 2.9, "waist": 4.2}[frame]
    cw = min(W, H * 9 / 16, hw * k)
    ch = cw * 16 / 9
    if ch > H:
        ch, cw = H, H * 9 / 16
    top = max(0, min(H - ch, top_s - 0.09 * ch))
    left = max(0, min(W - cw, hcx - cw / 2))
    return (int(left), int(top), int(left + cw), int(top + ch))


def split_lines(words, widths=None):
    """Best contiguous split into 1-3 lines: balanced widths (largest font). widths = text width per word."""
    n = len(words)
    if n <= 1:
        return [words]
    wd = widths or [len(x) for x in words]
    cands = [[words]] if n <= 2 else []
    for i in range(1, n):
        cands.append([words[:i], words[i:]])
        for j in range(i + 1, n):
            cands.append([words[:i], words[i:j], words[j:]])
    cw = dict(zip(range(n), wd))
    def span(ln):
        return sum(wd[words.index(x)] if x in words else len(x) for x in ln) + 0.26 * (len(ln) - 1)
    best = min(cands, key=lambda c: max(span(l) for l in c) * 1.0 + 0.35 * len(c) * max(wd))
    return best


def draw_text(base, words, keyword, y_center, accent_yellow=("#FFF066", "#FFC400")):
    h, w = base.shape[:2]
    dev = any(E.has_dev(x) for x in words)
    path = str(Path(__file__).resolve().parent / "fonts" / ("mukta_Mukta-ExtraBold.ttf" if dev else "poppins_Poppins-Bold.ttf"))
    ref = 100
    meas = ImageDraw.Draw(Image.new("L", (1, 1)))
    f = ImageFont.truetype(path, ref)
    lines = split_lines(words, [meas.textlength(x if dev else x.upper(), font=f) / ref for x in words])
    sp = ref * 0.26

    def lw(ln):
        return sum(meas.textlength(x if dev else x.upper(), font=f) for x in ln) + sp * (len(ln) - 1)
    size = int(ref * min(0.86 * w / max(lw(l) for l in lines), 0.095 * h / (0.72 if not dev else 0.9)))
    f = ImageFont.truetype(path, size)
    cap = -f.getbbox("H", anchor="ls")[1] if not dev else round(size * 0.65)
    lh = round(cap * 1.32)
    sp = size * 0.26
    kw = "".join(c for c in keyword.lower() if c.isalnum()) if keyword else None
    white, gold = Image.new("L", (w, h), 0), Image.new("L", (w, h), 0)
    dw, dg = ImageDraw.Draw(white), ImageDraw.Draw(gold)
    y0 = y_center - (len(lines) * lh) / 2 + lh * 0.5 + cap / 2
    for i, ln in enumerate(lines):
        wid = sum(meas.textlength(x if dev else x.upper(), font=f) for x in ln) + sp * (len(ln) - 1)
        x = (w - wid) / 2
        for word in ln:
            t = word if dev else word.upper()
            is_kw = kw and "".join(c for c in word.lower() if c.isalnum()) == kw
            (dg if is_kw else dw).text((x, y0 + i * lh), t, font=f, anchor="ls", fill=255)
            x += meas.textlength(t, font=f) + sp
    wm = np.asarray(white).astype(np.float32) / 255
    gm = np.asarray(gold).astype(np.float32) / 255
    um = np.maximum(wm, gm)
    sh = cv2.GaussianBlur(um, (0, 0), size * 0.06)
    M = np.float32([[1, 0, 0], [0, 1, size * 0.05]])
    sh = cv2.warpAffine(sh, M, (w, h)) * 0.75
    out = base * (1 - sh[..., None])
    out = out * (1 - wm[..., None]) + wm[..., None]
    ys = np.nonzero(gm.max(1) > 0.5)[0]
    if len(ys):
        g = E.vgrad_fill((h, w), ys.min(), ys.max(), rgb(accent_yellow[0]), rgb(accent_yellow[1]))
        out = out * (1 - gm[..., None]) + g * gm[..., None]
    return out, size


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("photo")
    p.add_argument("output")
    p.add_argument("--text", required=True, help="3-6 words, e.g. 'UPSCALE BLURRY IMAGES TO 4K'")
    p.add_argument("--keyword", help="the ONE word in yellow (default: first number word, else last word)")
    p.add_argument("--mood", choices=list(MOODS), default="tech")
    p.add_argument("--bg-image", help="your own background photo; it is blurred and darkened")
    p.add_argument("--frame", choices=["chest", "waist"], default="chest")
    p.add_argument("--mask", help="reuse a subject mask PNG for the PHOTO (same size)")
    p.add_argument("--object", help="PNG with transparent background (phone, mic, laptop...) shown in the hand")
    p.add_argument("--object-pos", default="0.72,0.62,0.30", help="x,y,size as fractions of width/height/width")
    p.add_argument("--text-y", type=float, default=0.65, help="text vertical center, fraction of height (0.65 = lower chest)")
    p.add_argument("--glow", type=float, default=1.0)
    p.add_argument("--vignette", type=float, default=1.0)
    p.add_argument("--size", default="1080x1920", help="WxH, e.g. 2160x3840 for 4K")
    p.add_argument("--no-model", action="store_true", help="skip rembg, use GrabCut only")
    a = p.parse_args()

    words = a.text.split()
    notes = []
    if not 3 <= len(words) <= 6:
        notes.append(f"{len(words)} words: reel cover text works best at 3-6 words")
    kw = a.keyword or next((x for x in words if any(c.isdigit() for c in x)), words[-1])
    if kw.lower().strip(".,!?") not in [x.lower().strip(".,!?") for x in words]:
        notes.append(f"keyword '{kw}' is not in the text")
    W, H = (int(v) for v in a.size.lower().split("x"))

    img = Image.open(a.photo).convert("RGB")
    mask = (np.asarray(Image.open(a.mask).convert("L")).astype(np.float32) / 255 if a.mask
            else E.make_mask(img, "grabcut" if a.no_model else "auto"))
    if mask.shape != (img.height, img.width):
        mask = cv2.resize(mask, (img.width, img.height), interpolation=cv2.INTER_CUBIC).clip(0, 1)
    box = frame_crop(img, mask, a.frame)
    img_c = img.crop(box).resize((W, H), Image.LANCZOS)
    m_c = cv2.resize(mask[box[1]:box[3], box[0]:box[2]], (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 1)
    m_c = cv2.GaussianBlur(cv2.erode(m_c, E.ell(1)), (0, 0), max(0.6, W / 1500))
    fg = np.asarray(img_c).astype(np.float32) / 255

    bg = photo_bg(a.bg_image, W, H) if a.bg_image else make_bg(W, H, a.mood)
    acc = rgb(MOODS[a.mood][2])
    rows = np.nonzero(m_c.max(1) > 0.5)[0]
    head = E.head_info(m_c)
    hx, hy = (head[0], (rows[0] + 0.12 * H) if len(rows) else H * 0.2) if head else (W / 2, H * 0.2)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    glow = np.clip(1 - np.sqrt(((xx - hx) / (0.62 * W)) ** 2 + ((yy - hy) / (0.40 * H)) ** 2), 0, 1) ** 1.6
    bg = E.screen(bg, acc * 0.9 + 0.1, glow * 0.62 * a.glow)
    comp = bg * (1 - m_c[..., None]) + fg * m_c[..., None]
    edge = np.clip(m_c - cv2.erode(m_c, E.ell(W * 0.003)), 0, 1)
    comp = E.screen(comp, acc * 0.5 + 0.5, cv2.GaussianBlur(edge, (0, 0), W * 0.0015) * 0.45 * m_c * a.glow)
    # lower scrim for text contrast, then vignette
    sc = np.clip((yy / H - 0.45) / 0.55, 0, 1) ** 1.5 * 0.45
    comp = comp * (1 - sc[..., None])
    v = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.70)) ** 2)
    comp = comp * (1 - np.clip(v - 0.5, 0, 1)[..., None] * 0.6 * a.vignette)

    if a.object:
        ob = Image.open(a.object).convert("RGBA")
        ox, oy, osz = (float(v) for v in a.object_pos.split(","))
        tw = int(osz * W)
        ob = ob.resize((tw, int(ob.height * tw / ob.width)), Image.LANCZOS)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        lay.alpha_composite(ob, (int(ox * W - tw / 2), int(oy * H - ob.height / 2)))
        la = np.asarray(lay).astype(np.float32) / 255
        al = la[..., 3]
        comp = E.screen(comp, acc * 0.7 + 0.3, cv2.GaussianBlur(al, (0, 0), W * 0.02) * 0.8)  # slight glow
        comp = comp * (1 - al[..., None]) + la[..., :3] * al[..., None]

    comp, size = draw_text(comp, words, kw, a.text_y * H)
    out = Image.fromarray((np.clip(comp, 0, 1) * 255 + 0.5).astype(np.uint8))
    out.save(a.output)
    print(f"wrote {a.output} ({W}x{H}); text size {size}px; keyword '{kw}' in yellow")

    # safe-zone preview: Reels UI (top 12%, bottom 22%, right 14%) and the 3:4 profile-grid crop
    pv = out.convert("RGBA")
    ov = Image.new("RGBA", pv.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rectangle((0, 0, W, 0.12 * H), fill=(255, 0, 0, 70))
    d.rectangle((0, 0.78 * H, W, H), fill=(255, 0, 0, 70))
    d.rectangle((0.86 * W, 0.12 * H, W, 0.78 * H), fill=(255, 0, 0, 55))
    gh = W * 4 / 3
    gy0 = (H - gh) / 2
    d.rectangle((0, 0, W, gy0), fill=(0, 0, 0, 120))
    d.rectangle((0, gy0 + gh, W, H), fill=(0, 0, 0, 120))
    pv.alpha_composite(ov)
    sp = Path(a.output)
    pv.convert("RGB").resize((W // 2, H // 2)).save(sp.with_name(sp.stem + "_safe.png"))
    print(f"wrote {sp.stem}_safe.png: red = Reels UI zones, dark bands = cropped in the 3:4 profile grid. Keep face + keyword in the clear area.")
    tb = a.text_y * H + 0.09 * H
    if tb > 0.78 * H:
        notes.append("text runs into the bottom UI zone: use --text-y 0.64 or fewer words")
    for n in notes:
        print("note:", n)


if __name__ == "__main__":
    main()
