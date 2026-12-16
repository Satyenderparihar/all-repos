# -*- coding: utf-8 -*-
"""kit.py: drawing toolkit for the engine -- shaped text (Devanagari via raqm),
frames (sticker / polaroid / print / card / paper / clean), stamps, pins,
strings, doodle accents, procedural backgrounds and easing.

Everything returns RGBA sprites sized to their real ink bounds (+ padding), so
the layout engine always knows the true footprint: nothing gets clipped and
nothing silently overlaps.
"""
import math, os, re, unicodedata, zlib
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import styles

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
FONTS = os.path.join(ROOT, "📁 🔤 Display Fonts") if os.path.exists(os.path.join(ROOT, "📁 🔤 Display Fonts")) else os.path.join(ROOT, "fonts")
DEV = re.compile("[ऀ-ॿ]")


# ------------------------------------------------------------------ easing
def clamp(v, a=0.0, b=1.0):
    return a if v < a else b if v > b else v

def ease_out_expo(p):
    return 1.0 if p >= 1 else 1 - 2 ** (-10 * p)

def ease_out_cubic(p):
    return 1 - (1 - p) ** 3

def ease_in_out(p):
    return p * p * (3 - 2 * p)

def ease_out_back(p, s=1.6):
    p -= 1
    return 1 + (s + 1) * p ** 3 + s * p ** 2


# ------------------------------------------------------------------ fonts & text
@lru_cache(maxsize=128)
def _font(rel, size):
    """rel is a path under fonts/, optionally 'path@700' to pick a weight on a variable font."""
    path, _, wght = rel.partition("@")
    f = ImageFont.truetype(os.path.join(FONTS, path), max(8, int(size)), layout_engine=ImageFont.Layout.RAQM)
    if wght:
        try:
            f.set_variation_by_axes([float(wght)])
        except Exception:
            pass
    return f

def font(role, size, text=""):
    lat, dev = styles.FONT_FILES[role]
    return _font(dev if DEV.search(text or "") else lat, int(size))

MARKS = {"*": "acc", "^": "alt", "_": "hl", "~": "ul"}
TRAIL = "।॥,.!?:;\"'”’"

# symbols the bundled Hindi/display fonts don't contain -> nearest glyph they do (no tofu boxes on screen)
GLYPH_SUBS = {"→": "»", "⟶": "»", "➜": "»", "←": "«", "⟵": "«", "✓": "√", "✔": "√", "✗": "x", "✘": "x",
              "•": "·", "…": "...", "“": '"', "”": '"', "‘": "'", "’": "'", "×": "x"}

SUPERSCRIPTS = {
    "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4",
    "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9",
    "⁺": "+", "⁻": "-", "⁼": "=", "⁽": "(", "⁾": ")",
}

TOFU_EMOJI_PATTERN = re.compile(r"[\uFFFD\u25A0-\u25FF\U0001F000-\U0001FAFF\u2600-\u27BF]")
ALLOWED_SYMBOLS = {'*', '^', '_', '~', '[', ']', '$', '%', '+', '=', '<', '>', '/', '\\', '°', '«', '»', '·', '—', '–', '#', '@', '&'}


def sanitize_scene_text(text):
    """Sanitizer function for every scene text string (title, subtitle, caption, label):
    - Normalizes Unicode to NFC so Devanagari matras stay combined with base consonants
    - Replaces superscripts (e.g. ³ -> 3, ² -> 2) so units like m3 don't trigger tofu boxes
    - Replaces common unsupported symbols with their safe substitutes
    - Strips tofu boxes, unrendered symbols and emojis
    - Allows only valid letters (L), numbers (N), combining marks (M), punctuation (P), spaces (Zs),
      plus ZWJ/ZWNJ (\u200C, \u200D) and rich markup characters (*, ^, _, ~, [, ])
    - Collapses consecutive whitespace and trims.
    """
    if not text or not isinstance(text, str):
        return ""
    text = unicodedata.normalize("NFC", text)
    for k, v in SUPERSCRIPTS.items():
        text = text.replace(k, v)
    for k, v in GLYPH_SUBS.items():
        text = text.replace(k, v)
    text = TOFU_EMOJI_PATTERN.sub("", text)
    cleaned = []
    for ch in text:
        cat = unicodedata.category(ch)
        if cat[0] in ("L", "N", "M", "P") or cat == "Zs" or ch in ALLOWED_SYMBOLS or ch in ("\u200c", "\u200d"):
            cleaned.append(ch)
    text = "".join(cleaned)
    return re.sub(r"\s+", " ", text).strip()


def safe_glyphs(text, f):
    text = sanitize_scene_text(text)
    out = []
    for ch in text:
        if ch in GLYPH_SUBS:
            try:
                if f.getmask(ch).getbbox() and ch not in "→⟶➜←⟵✓✔✗✘":
                    out.append(ch); continue
            except Exception:
                pass
            out.append(GLYPH_SUBS[ch])
        else:
            out.append(ch)
    return "".join(out)


def parse_rich(text):
    """Inline emphasis markup (spans may cover several words):
        *word*   accent colour          ^word^   second accent colour
        _word_   highlighter box        [word]   outlined box
        ~word~   hand-drawn underline
    'राणा _104 साल_ तक' -> [('राणा', {}), ('104', {hl}), ('साल', {hl}), ('तक', {})]"""
    text = sanitize_scene_text(text)
    out, active = [], set()
    for tok in text.split():
        w, flags = tok, set(active)
        while len(w) > 1 and (w[0] in MARKS or w[0] == "["):
            m = "box" if w[0] == "[" else MARKS[w[0]]
            flags.add(m); active.add(m); w = w[1:]
        trail = ""
        while w and w[-1] in TRAIL and len(w) > 1:
            trail, w = w[-1] + trail, w[:-1]
        while len(w) > 1 and ((w[-1] in MARKS and MARKS[w[-1]] in flags) or (w[-1] == "]" and "box" in flags)):
            active.discard("box" if w[-1] == "]" else MARKS[w[-1]]); w = w[:-1]
        out.append((w + trail, frozenset(flags)))
    return out

def serialize(words):
    """Inverse of parse_rich for a list of (word, flags[, width]) -- used to re-render wrapped lines."""
    out = []
    for item in words:
        w, fl = item[0], item[1]
        for f, (a, b) in (("acc", ("*", "*")), ("alt", ("^", "^")), ("hl", ("_", "_")), ("ul", ("~", "~")), ("box", ("[", "]"))):
            if f in fl:
                w = a + w + b
        out.append(w)
    return " ".join(out)

def wrap(words, role, size, max_w, sample):
    f = font(role, size, sample)
    sp = f.getlength(" ")
    lines, cur, cw = [], [], 0.0
    for w, fl in words:
        ww = f.getlength(w)
        if cur and cw + sp + ww > max_w:
            lines.append(cur)
            cur, cw = [], 0.0
        cur.append((w, fl, ww))
        cw += (sp if len(cur) > 1 else 0) + ww
    if cur:
        lines.append(cur)
    return lines, f, sp

def _widest(lines, sp):
    return max(sum(w[2] for w in l) + sp * (len(l) - 1) for l in lines)

def fit_text(text, role, size, max_w, max_lines=2, min_size=18, balance=True):
    """Shrink until it wraps into max_lines within max_w, then BALANCE the lines
    (narrowest width that keeps the same line count) so no single orphan word
    hangs on the last line. Returns (size, lines, font, space)."""
    words = parse_rich(text)
    s = size
    while True:
        lines, f, sp = wrap(words, role, s, max_w, text)
        if (len(lines) <= max_lines and _widest(lines, sp) <= max_w) or s <= min_size:
            break
        s = int(s * 0.92)
    if balance and len(lines) > 1:
        lo, hi = _widest(lines, sp) * 0.4, _widest(lines, sp)
        best = lines
        for _ in range(12):
            mid = (lo + hi) / 2
            trial, _, _ = wrap(words, role, s, mid, text)
            if len(trial) <= len(lines):
                best, hi = trial, mid
            else:
                lo = mid
        lines = best
    return s, lines, f, sp

def readable_on(bg):
    """Black or white text, whichever reads better on bg (WCAG-ish luminance)."""
    r, g, b = [c / 255 for c in bg[:3]]
    return (18, 18, 20) if (0.2126 * r + 0.7152 * g + 0.0722 * b) > 0.45 else (255, 255, 255)

def text_block(text, role, size, color, max_w, max_lines=2, align="left", accent=None,
               stroke=0, stroke_color=(0, 0, 0), shadow=0, line_gap=1.08, upper=False, tracking=0.0,
               alt=None, hl=None, deco=None):
    """Render rich text (see parse_rich markup) into a tight RGBA sprite. Returns (sprite, info)
    where info has per-word boxes (for karaoke highlights) and the final font size."""
    if upper:
        text = text.upper()
    text = safe_glyphs(text, font(role, size, text))
    s, lines, f, sp = fit_text(text, role, size, max_w, max_lines)
    dev = bool(DEV.search(text))
    lh = s * (1.28 if dev else 1.12) * line_gap
    pad = int(s * 0.32) + stroke + (int(math.ceil(shadow * 3.2)) + 2 if shadow else 0)   # room for the full blur tail
    widths = [sum(w[2] for w in l) + (sp + tracking * s) * (len(l) - 1) for l in lines]
    W = int(max(widths) + pad * 2)
    H = int(lh * len(lines) + pad * 2 - (lh - s * (1.05 if dev else 0.95)))
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    asc = f.getmetrics()[0]
    boxes = []
    hl = hl or accent or (255, 210, 0)
    deco = deco or accent or (230, 60, 50)
    top_k, bot_k = (0.98 if dev else 0.82), (0.30 if dev else 0.22)
    for i, (l, lw) in enumerate(zip(lines, widths)):
        x = pad + (0 if align == "left" else (max(widths) - lw) / (2 if align == "center" else 1))
        base = pad + asc * (0.92 if dev else 1.0) + i * lh
        for j, (w, fl, ww) in enumerate(l):
            nxt = l[j + 1][1] if j + 1 < len(l) else frozenset()
            col = color
            if "hl" in fl:   # highlighter: continuous bar across a highlighted span
                ext = sp + tracking * s if "hl" in nxt else 0
                d.rounded_rectangle([x - s * 0.10, base - s * top_k, x + ww + ext + s * 0.10, base + s * bot_k],
                                    int(s * 0.12), fill=tuple(hl) + (255,))
                col = readable_on(hl)
            elif "acc" in fl and accent:
                col = accent
            elif "alt" in fl and alt:
                col = alt
            if "box" in fl:
                d.rounded_rectangle([x - s * 0.14, base - s * top_k - s * 0.04, x + ww + s * 0.14, base + s * bot_k + s * 0.04],
                                    int(s * 0.14), outline=tuple(deco) + (255,), width=max(3, int(s * 0.07)))
            d.text((x, base), w, font=f, fill=col, anchor="ls", stroke_width=stroke, stroke_fill=stroke_color)
            if "ul" in fl:
                pts = squiggle(x, x + ww, base + s * 0.16, s * 0.05, seed=len(w))
                d.line(pts, fill=tuple(deco) + (255,), width=max(3, int(s * 0.07)), joint="curve")
            boxes.append((x, base - s * (0.95 if dev else 0.8), ww, s * (1.25 if dev else 1.05), w))
            x += ww + sp + tracking * s
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (8, 6, 5, 0))
        sh.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(shadow)).point(lambda v: int(v * 0.62)))
        base_im = Image.new("RGBA", im.size, (0, 0, 0, 0))
        base_im.alpha_composite(sh, (0, max(1, shadow // 2)))
        base_im.alpha_composite(im)
        im = base_im
    return im, {"size": s, "boxes": boxes, "lines": len(lines), "pad": pad}


# ------------------------------------------------------------------ sprite helpers
def fit_into(im, w, h):
    r = min(w / im.width, h / im.height)
    return im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)

def trim(im):
    bb = im.getchannel("A").getbbox() if im.mode == "RGBA" else None
    return im.crop(bb) if bb else im

def with_alpha(im, op):
    if op >= 0.999:
        return im
    im = im.copy()
    im.putalpha(im.getchannel("A").point(lambda v: int(v * op)))
    return im

SHADOW_TINT = (26, 20, 16)      # warm near-black: real shadows pick up the colour of the surface, never pure #000


def shadow(im, blur=14, dx=0, dy=10, alpha=0.55, color=None):
    """NATURAL two-tier drop shadow (v3). Fixes the v2 'sharp cut' shadow:
      * the canvas is padded by 3.2 x blur (a Gaussian tail reaches ~3 sigma), so the shadow fades to exactly 0
        before the sprite edge -- the old 2 x blur padding clipped it into a hard straight line;
      * a tight CONTACT shadow (where the object touches the surface) + a wide soft AMBIENT shadow, instead of
        one heavy dark blob; the ambient tier is lighter and offset further, like real light;
      * warm-tinted, never pure black, and total opacity is capped so a shadow never reads as a black outline.
    Signature unchanged: blur/dy/alpha describe the ambient (main) shadow."""
    color = tuple(color or SHADOW_TINT)
    blur = max(1, int(blur))
    pad = int(math.ceil(blur * 3.2)) + max(abs(dx), abs(dy)) + 2
    W, H = im.width + pad * 2, im.height + pad * 2
    src = im.getchannel("A")
    alpha = min(alpha, 0.35)                       # subtle, professional natural shadow: never dark, muddy or pasted-on
    cb = max(1, int(blur * 0.28))                 # contact tier
    a_amb = Image.new("L", (W, H), 0)
    a_amb.paste(src, (pad + dx, pad + dy))
    a_amb = np.asarray(a_amb.filter(ImageFilter.GaussianBlur(blur)), np.float32) * (alpha * 0.78)
    a_con = Image.new("L", (W, H), 0)
    a_con.paste(src, (pad + int(dx * 0.3), pad + int(dy * 0.3)))
    a_con = np.asarray(a_con.filter(ImageFilter.GaussianBlur(cb)), np.float32) * (alpha * 0.55)
    a = 255.0 - (255.0 - a_amb) * (255.0 - a_con) / 255.0          # screen-combine: tiers add up without banding
    edge = max(2, pad // 6)                                          # belt and braces: feather the outer border to 0
    ramp = np.minimum(np.arange(W, dtype=np.float32)[None, :], np.arange(W, dtype=np.float32)[::-1][None, :])
    ramp = np.minimum(ramp, np.minimum(np.arange(H, dtype=np.float32)[:, None], np.arange(H, dtype=np.float32)[::-1][:, None]))
    a *= np.clip(ramp / edge, 0, 1)
    out = Image.new("RGBA", (W, H), color + (0,))
    out.putalpha(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
    out.alpha_composite(im, (pad, pad))
    return out


def ground_shadow(w, h, alpha=0.28, color=None):
    """Soft elliptical contact shadow for something standing on a surface (characters, props on the ground).
    Subtle, natural, and fully feathered -- never a heavy or hard-edged oval."""
    color = tuple(color or SHADOW_TINT)
    w, h = max(4, int(w)), max(2, int(h))
    pad = int(h * 1.2) + 4
    W, H = w + pad * 2, h + pad * 2
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot((xx - W / 2) / (w / 2), (yy - H / 2) / (h / 2))
    a = np.clip(1.0 - r, 0, 1) ** 1.6 * 255 * alpha
    core = np.clip(1.0 - r / 0.45, 0, 1) ** 2 * 255 * alpha * 0.5      # subtle core right under the feet
    a = np.clip(a + core, 0, 255)
    out = Image.new("RGBA", (W, H), color + (0,))
    out.putalpha(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(max(1, h * 0.12))))
    return out

def dilate_alpha(a, px):
    """Fast alpha dilation (for sticker outlines): work at 1/4 scale."""
    k = 4
    small = a.resize((max(1, a.width // k), max(1, a.height // k)), Image.BILINEAR)
    r = max(1, int(round(px / k)))
    small = small.filter(ImageFilter.MaxFilter(2 * r + 1))
    big = small.resize(a.size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.2))
    return big.point(lambda v: 255 if v > 90 else int(v * 2.8))

def rounded(w, h, r, fill, outline=None, width=0):
    im = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, int(w) - 1, int(h) - 1], r, fill=fill, outline=outline, width=width)
    return im


# ------------------------------------------------------------------ frames for assets & photos
def frame_clean(im, S, color=(255, 255, 255)):
    """Asset with crisp professional contour outline + subtle natural shadow."""
    if im.mode == "RGBA" and (np.asarray(im.getchannel("A")) < 255).any():
        px = max(2, int(round(0.018 * max(im.size))))
        pad = px + 2
        base = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
        base.paste(im, (pad, pad))
        edge = dilate_alpha(base.getchannel("A"), px)
        out = Image.new("RGBA", base.size, color + (0,))
        out.putalpha(edge)
        out.alpha_composite(base)
        return shadow(out, blur=int(12 * S), dy=int(5 * S), alpha=0.12)
    return shadow(im, blur=int(12 * S), dy=int(5 * S), alpha=0.10)

def frame_sticker(im, S, color=(255, 255, 255)):
    """Contour sticker: crisp die-cut outline + subtle natural drop-shadow."""
    px = int(max(4, 0.028 * max(im.size)))
    pad = px + 4
    base = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    base.paste(im, (pad, pad))
    edge = dilate_alpha(base.getchannel("A"), px)
    out = Image.new("RGBA", base.size, color + (0,))
    out.putalpha(edge)
    out.alpha_composite(base)
    return shadow(out, blur=int(14 * S), dy=int(6 * S), alpha=0.12)

def frame_paper(im, S):
    return frame_sticker(im, S, color=(252, 249, 240))

def _tape(w, h, rot):
    t = Image.new("RGBA", (int(w), int(h)), (236, 226, 196, 175))
    n = (np.random.default_rng(3).random((int(h), int(w))) * 30).astype(np.uint8)
    t.putalpha(Image.fromarray((175 - n).astype(np.uint8)))
    return t.rotate(rot, expand=True, resample=Image.BICUBIC)

def photo_crop(src, aspect):
    """Center-crop an image to aspect (w/h)."""
    w, h = src.size
    if w / h > aspect:
        nw = int(h * aspect); x = (w - nw) // 2
        return src.crop((x, 0, x + nw, h))
    nh = int(w / aspect); y = (h - nh) // 2
    return src.crop((0, y, w, y + nh))

def frame_polaroid(img, S, caption="", ink=(30, 28, 26), tilt=0.0, pin=None):
    """img must already be cropped/sized. White instant-photo card + handwritten caption + tape."""
    b = int(img.width * 0.06)
    bottom = int(img.width * (0.24 if caption else 0.10))
    card = Image.new("RGBA", (img.width + 2 * b, img.height + b + bottom), (246, 243, 236, 255))
    card.paste(img.convert("RGB"), (b, b))
    if caption:
        t, _ = text_block(caption, "hand", bottom * 0.42, ink, card.width - 2 * b, max_lines=1, align="center")
        card.alpha_composite(t, ((card.width - t.width) // 2, img.height + b + (bottom - t.height) // 2))
    if pin:
        p = pushpin(int(26 * S), pin)
        card.alpha_composite(p, ((card.width - p.width) // 2, 2))
    else:
        tp = _tape(card.width * 0.34, max(18, card.width * 0.07), -3)
        big = Image.new("RGBA", (card.width, card.height + tp.height // 2), (0, 0, 0, 0))
        big.alpha_composite(card, (0, tp.height // 2))
        big.alpha_composite(tp, ((card.width - tp.width) // 2, 0))
        card = big
    if tilt:
        card = card.rotate(tilt, expand=True, resample=Image.BICUBIC)
    return shadow(card, blur=int(14 * S), dy=int(6 * S), alpha=0.14)

def frame_print(img, S, caption="", ink=(30, 28, 26), tilt=0.0):
    b = max(6, int(img.width * 0.025))
    card = Image.new("RGBA", (img.width + 2 * b, img.height + 2 * b), (240, 236, 226, 255))
    card.paste(img.convert("RGB"), (b, b))
    if tilt:
        card = card.rotate(tilt, expand=True, resample=Image.BICUBIC)
    return shadow(card, blur=int(14 * S), dy=int(6 * S), alpha=0.12)

def frame_card(img, S, look, caption=""):
    """Framed rectangular card: soft box-shadow (0px 6px 14px rgba(0, 0, 0, 0.12))."""
    r = int(22 * S)
    pad = int(14 * S)
    head = 0
    cap = None
    if caption:
        cap, _ = text_block(caption, "body", 30 * S, look["ink"], img.width, max_lines=1)
        head = cap.height
    W, H = img.width + 2 * pad, img.height + 2 * pad + head
    panel = rounded(W, H, r, tuple(look["panel"][:3]) + (250,), outline=tuple(min(255, c + 40) for c in look["panel"][:3]), width=max(1, int(2 * S)))
    mask = rounded(img.width, img.height, int(r * 0.7), (255, 255, 255, 255)).getchannel("A")
    im = img.convert("RGBA")
    im.putalpha(Image.fromarray(np.minimum(np.array(im.getchannel("A")), np.array(mask))))
    panel.alpha_composite(im, (pad, pad))
    if cap:
        panel.alpha_composite(cap, (pad - int(cap.width * 0) , pad + img.height))
    return shadow(panel, blur=int(14 * S), dy=int(6 * S), alpha=0.12)

def pushpin(d, color):
    im = Image.new("RGBA", (d * 2, d * 2), (0, 0, 0, 0))
    g = ImageDraw.Draw(im)
    g.ellipse([d * 0.35, d * 0.45, d * 1.65, d * 1.75], fill=(0, 0, 0, 90))
    g.ellipse([d * 0.25, d * 0.25, d * 1.55, d * 1.55], fill=tuple(color) + (255,))
    g.ellipse([d * 0.55, d * 0.45, d * 0.95, d * 0.85], fill=(255, 255, 255, 150))
    return im.resize((d, d), Image.LANCZOS)


# ------------------------------------------------------------------ stamps, pills, bars
def _ink_wear(im, seed, floor=0.38, coarse=3, fine=True):
    """Uneven rubber-stamp ink: pressure falls off across the face, pores and specks drop out. Soft, never binary."""
    W, H = im.size
    rng = np.random.default_rng(seed)
    n1 = np.asarray(Image.fromarray((rng.random((H // (coarse * 6) + 2, W // (coarse * 6) + 2)) * 255).astype(np.uint8))
                    .resize((W, H), Image.BICUBIC), np.float32) / 255
    press = np.clip(0.55 + 0.6 * n1, floor, 1.0)
    if fine:
        n2 = np.asarray(Image.fromarray((rng.random((H // coarse + 1, W // coarse + 1)) * 255).astype(np.uint8))
                        .resize((W, H), Image.BILINEAR), np.float32) / 255
        press *= np.where(n2 > 0.16, 1.0, 0.25)
    a = np.asarray(im.getchannel("A"), np.float32) * press
    im = im.copy()
    im.putalpha(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)))  # ink bleed
    return im


def stamp(text, color, h, seed=None):
    """Classic double-ruled rubber stamp (family 'rubber'). The angle and wear are seeded per text, so two stamps
    in one video never look like copies of each other."""
    text = text.upper()
    sd = zlib.crc32(text.encode("utf-8")) if seed is None else int(seed)
    f = font("display", h * 0.52, text)
    tw = f.getlength(text)
    W, H = int(tw + h * 0.9), int(h)
    S2 = 2
    im = Image.new("RGBA", (W * S2, H * S2), (0, 0, 0, 0))
    g = ImageDraw.Draw(im)
    lw = max(3, int(h * 0.06)) * S2
    g.rounded_rectangle([lw, lw, W * S2 - lw, H * S2 - lw], int(h * 0.12) * S2, outline=tuple(color) + (255,), width=lw)
    g.rounded_rectangle([lw * 2.6, lw * 2.6, W * S2 - lw * 2.6, H * S2 - lw * 2.6], int(h * 0.08) * S2,
                        outline=tuple(color) + (255,), width=max(2, lw // 3))
    f2 = font("display", h * 0.52 * S2, text)
    g.text((W * S2 / 2, H * S2 / 2), text, font=f2, fill=tuple(color) + (255,), anchor="mm")
    im = _ink_wear(im.resize((W, H), Image.LANCZOS), sd)
    ang = (-9.0, -5.5, 4.0, -7.5, 6.0, -3.5)[sd % 6]
    return im.rotate(ang, expand=True, resample=Image.BICUBIC)


# ------------------------------------------------------------------ emphasis families (v3 variety engine)
# A video that slams the same rubber stamp 5-6 times looks cheap. The variety engine (variety.py) allows the
# rubber stamp at most twice per video and turns every other "stamp" beat into one of these designs instead.
def seal(text, color, h, seed=None):
    """Oval notary seal: double ring, dotted inner track, the word knocked out of a solid band. Family 'seal'.
    Oval (not round) so even a long word stays large and readable inside a short stamp slot."""
    text = text.upper()
    sd = zlib.crc32(text.encode("utf-8")) if seed is None else int(seed)
    S2 = 2
    Hh = int(h * 1.12)
    f0 = font("display", Hh * 0.36, text)
    Ww = int(max(Hh * 1.45, f0.getlength(text) + Hh * 0.95))
    W2, H2 = Ww * S2, Hh * S2
    im = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    g = ImageDraw.Draw(im)
    c = tuple(color) + (255,)
    lw = max(3, int(Hh * 0.045)) * S2
    g.ellipse([lw, lw, W2 - lw, H2 - lw], outline=c, width=lw)
    ins = Hh * 0.13 * S2
    g.ellipse([ins, ins, W2 - ins, H2 - ins], outline=c, width=max(2, lw // 2))
    cx, cy = W2 / 2, H2 / 2
    rx, ry = W2 / 2 - ins * 0.55, H2 / 2 - ins * 0.55
    for k in range(34):                                  # dotted track between the rings
        a = 2 * math.pi * k / 34
        x, y = cx + math.cos(a) * rx, cy + math.sin(a) * ry
        rr = Hh * 0.014 * S2
        g.ellipse([x - rr, y - rr, x + rr, y + rr], fill=c)
    band_h = H2 * 0.44
    g.rectangle([W2 * 0.035, cy - band_h / 2, W2 * 0.965, cy + band_h / 2], fill=c)
    fs = band_h * 0.80
    f2 = font("display", fs, text)
    while f2.getlength(text) > W2 * 0.86 and fs > 10:
        fs *= 0.93
        f2 = font("display", fs, text)
    knock = Image.new("L", im.size, 0)
    ImageDraw.Draw(knock).text((cx, cy), text, font=f2, fill=255, anchor="mm")
    a = np.asarray(im.getchannel("A"), np.int16) - np.asarray(knock, np.int16)
    im.putalpha(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
    im = _ink_wear(im.resize((Ww, Hh), Image.LANCZOS), sd, floor=0.5)
    return im.rotate((5, -6, 4, -4)[sd % 4], expand=True, resample=Image.BICUBIC)


def tape(text, color, h, max_w, seed=None):
    """Strip of printed label tape slapped across the frame at an angle (family 'tape'): torn ends, slight sheen."""
    text = text.upper()
    sd = zlib.crc32(text.encode("utf-8")) if seed is None else int(seed)
    col = tuple(color[:3])
    fg = readable_on(col)
    t, _ = text_block(text, "display", h * 0.56, fg, max_w * 0.9, max_lines=1, tracking=0.04)
    t = trim(t)
    W, H = int(t.width + h * 1.1), int(h * 0.92)
    strip = Image.new("RGBA", (W, H), col + (255,))
    rng = np.random.default_rng(sd)
    m = np.ones((H, W), np.float32)
    for side in (0, 1):                                  # torn zig-zag ends
        for y in range(H):
            d = int(abs(rng.normal(0, h * 0.05)) + h * 0.02)
            if side == 0:
                m[y, :d] = 0
            else:
                m[y, W - d:] = 0
    sheen = np.linspace(1.08, 0.94, H, dtype=np.float32)[:, None]
    rgb = np.clip(np.asarray(strip, np.float32)[..., :3] * sheen[..., None], 0, 255)
    strip = Image.fromarray(np.dstack([rgb, m * 255]).astype(np.uint8), "RGBA")
    strip.alpha_composite(t, ((W - t.width) // 2, (H - t.height) // 2))
    return strip.rotate((-4.5, 3.5, -2.5, 5.0)[sd % 4], expand=True, resample=Image.BICUBIC)


def scrawl(text, color, ink, h, max_w, seed=None):
    """Handwritten marker word with a hand-drawn loop around it (family 'scrawl') -- an editor circling the point."""
    sd = zlib.crc32(text.encode("utf-8")) if seed is None else int(seed)
    t, _ = text_block(text, "hand", h * 0.62, tuple(ink[:3]), max_w * 0.78, max_lines=1)
    t = trim(t)
    pw, ph = int(h * 0.55), int(h * 0.42)
    W, H = t.width + pw * 2, t.height + ph * 2
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    im.alpha_composite(t, (pw, ph))
    pts = scribble_circle(W / 2, H / 2, W * 0.47, H * 0.44, n=120, wob=0.05, seed=sd % 97 + 1)
    pts = pts + pts[: len(pts) // 7]                     # overshoot: the pen goes a little past the start
    ImageDraw.Draw(im).line(pts, fill=tuple(color[:3]) + (235,), width=max(3, int(h * 0.07)), joint="curve")
    return im.rotate((-3, 2.5, -1.5, 3.5)[sd % 4], expand=True, resample=Image.BICUBIC)


def tab(text, look, h, max_w, seed=None):
    """Manila file-folder index tab with a typed label (family 'tab') -- archival, quiet, premium."""
    text = text.upper()
    sd = zlib.crc32(text.encode("utf-8")) if seed is None else int(seed)
    paper = (236, 222, 186)
    t, _ = text_block(text, "mono", h * 0.42, (40, 34, 28), max_w * 0.85, max_lines=1, tracking=0.06)
    t = trim(t)
    W, H = int(t.width + h * 1.0), int(h * 0.95)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(im)
    sl = H * 0.32
    g.polygon([(sl, 0), (W - sl, 0), (W, H), (0, H)], fill=paper + (255,))
    g.line([(sl, 0), (W - sl, 0)], fill=(255, 250, 232, 255), width=max(2, int(h * 0.03)))
    acc = tuple(look.get("accent", (200, 40, 40))[:3])
    g.rectangle([W * 0.5 - t.width / 2 - h * 0.12, H - h * 0.14, W * 0.5 + t.width / 2 + h * 0.12, H - h * 0.08], fill=acc + (255,))
    im.alpha_composite(t, ((W - t.width) // 2, int((H - t.height) / 2 - h * 0.05)))
    im = _grain(im, sd, amp=7)
    return shadow(im, blur=int(h * 0.10), dy=int(h * 0.06), alpha=0.35)


EMPHASIS_FAMILIES = ("rubber", "seal", "tape", "scrawl", "tab")


def emphasis(family, text, look, h, max_w, S, seed=None):
    """One entry point for every emphasis design. Returns (sprite, entrance)."""
    col = tuple(look.get("stamp_color", look["accent"]))[:3]
    if family == "seal":
        return seal(text, col, h * 0.95, seed), "drop"
    if family == "tape":
        return tape(text, look.get("accent2", col), h * 0.8, max_w, seed), "wipe"
    if family == "scrawl":
        ink = look.get("accent2") if sum(look["ink"][:3]) > 384 else look["ink"]
        return scrawl(text, col, ink, h, max_w, seed), "wipe"
    if family == "tab":
        return tab(text, look, h * 0.8, max_w, seed), "rise"
    return stamp(text, col, h, seed), "slam"


# ------------------------------------------------------------------ kicker (case-file tag) designs
KICKER_VARIANTS = ("bar", "chip", "bracket", "rule", "index")


def _tag_text(text, size, color, max_w, sh=0):
    """Mono tag text that never shrinks below ~80% of its size: a long tag wraps onto 2 lines instead
    (v2 shrank a long 'CASE FILE ... // ...' to an unreadable 18 px)."""
    im, inf = text_block(text, "mono", size, color, max_w, max_lines=1, upper=True, tracking=0.08, shadow=sh)
    if inf["size"] < size * 0.8:
        im, inf = text_block(text, "mono", size * 0.9, color, max_w, max_lines=2, upper=True, tracking=0.06, shadow=sh,
                             align="left")
    return trim(im)


def kicker(text, variant, look, size, max_w, on_image=False, S=1.0, index=None):
    """The small top tag ("CASE FILE #BUR-2018 // DELHI", "BIG QUESTION"). v2 drew it at 30 px -- unreadable on a
    phone. v3 draws it at ~46-56 px with five designs so a video's chapter tags feel like a system, not a sticker.
      bar      accent bar + tracked mono (the classic)          chip     solid accent block, knocked-out text
      bracket  corner brackets framing the tag                  rule     text over a long hairline that extends
      index    big outlined chapter number + tag"""
    acc = tuple(look["accent"][:3])
    ink = (244, 240, 232) if on_image or sum(look["ink"][:3]) > 384 else tuple(look["ink"][:3])
    sh = int(5 * S) if on_image else 0
    if variant == "chip":
        fg = readable_on(acc)
        t = _tag_text(text, size, fg, max_w - size)
        px, py = int(size * 0.5), int(size * 0.30)
        box = rounded(t.width + px * 2, t.height + py * 2, int(size * 0.12), acc + (245,))
        box.alpha_composite(t, (px, py))
        return shadow(box, blur=int(8 * S), dy=int(4 * S), alpha=0.3) if on_image else box
    t = _tag_text(text, size, acc if variant in ("bar", "rule") else ink, max_w - size * 1.4, sh)
    if variant == "bracket":
        px, py = int(size * 0.55), int(size * 0.32)
        W, H = t.width + px * 2, t.height + py * 2
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        g = ImageDraw.Draw(im)
        L, lw = int(size * 0.55), max(3, int(size * 0.09))
        for (x, y, sx, sy) in ((0, 0, 1, 1), (W - 1, 0, -1, 1), (0, H - 1, 1, -1), (W - 1, H - 1, -1, -1)):
            g.line([(x, y + sy * L), (x, y), (x + sx * L, y)], fill=acc + (255,), width=lw)
        im.alpha_composite(t, (px, py))
        return im
    if variant == "rule":
        lw = max(2, int(size * 0.07))
        W = int(min(max_w, t.width * 1.9))
        im = Image.new("RGBA", (W, t.height + int(size * 0.45)), (0, 0, 0, 0))
        im.alpha_composite(t, (0, 0))
        g = ImageDraw.Draw(im)
        y = t.height + int(size * 0.22)
        g.rectangle([0, y, int(t.width * 0.35), y + lw * 2], fill=acc + (255,))
        g.rectangle([int(t.width * 0.35) + lw * 3, y + lw // 2, W, y + lw // 2 + max(1, lw // 2)], fill=ink + (150,))
        return im
    if variant == "index":
        num = f"{index:02d}" if isinstance(index, int) else "01"
        n = trim(text_block(num, "display", size * 1.9, acc, size * 4, max_lines=1, shadow=sh)[0])
        gap = int(size * 0.45)
        lw = max(2, int(size * 0.07))
        H = max(n.height, t.height)
        im = Image.new("RGBA", (n.width + gap * 2 + lw + t.width, H), (0, 0, 0, 0))
        im.alpha_composite(n, (0, (H - n.height) // 2))
        ImageDraw.Draw(im).rectangle([n.width + gap, int(H * 0.12), n.width + gap + lw, int(H * 0.88)], fill=ink + (190,))
        im.alpha_composite(t, (n.width + gap * 2 + lw, (H - t.height) // 2))
        return im
    bar = rounded(max(4, int(size * 0.16)), int(t.height * 1.3), max(2, int(size * 0.06)), acc + (255,))
    gap = int(size * 0.34)
    sp = Image.new("RGBA", (t.width + bar.width + gap, bar.height), (0, 0, 0, 0))
    sp.alpha_composite(bar, (0, 0))
    sp.alpha_composite(t, (bar.width + gap, (bar.height - t.height) // 2))
    return sp

def pill(text, role, size, fg, bg, max_w, pad=(0.45, 0.22), radius=None):
    t, info = text_block(text, role, size, fg, max_w - size, max_lines=1)
    pw, ph = int(size * pad[0]), int(size * pad[1])
    W, H = t.width + pw * 2 - info["pad"], t.height + ph * 2 - info["pad"]
    box = rounded(W, H, radius if radius is not None else H // 2, bg)
    box.alpha_composite(t, ((W - t.width) // 2, (H - t.height) // 2))
    return box


# ------------------------------------------------------------------ strings, doodles
def bezier(a, b, sag, n=40):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag
    return [((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * mx + t * t * b[0],
             (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * my + t * t * b[1]) for t in (i / n for i in range(n + 1))]

def draw_path(cv, pts, p, color, width):
    """Draw the first fraction p of a polyline onto an RGB canvas, anti-aliased-ish (2 passes)."""
    k = max(2, int(len(pts) * clamp(p)))
    seg = pts[:k]
    if len(seg) < 2:
        return
    g = ImageDraw.Draw(cv, "RGBA")
    g.line(seg, fill=tuple(color) + (90,), width=width + 2, joint="curve")
    g.line(seg, fill=tuple(color) + (255,), width=width, joint="curve")

def burst_points(cx, cy, r, n=7, a0=-150, a1=-30):
    out = []
    for i in range(n):
        ang = math.radians(a0 + (a1 - a0) * i / max(1, n - 1))
        out.append(((cx + math.cos(ang) * r, cy + math.sin(ang) * r),
                    (cx + math.cos(ang) * r * 1.35, cy + math.sin(ang) * r * 1.35)))
    return out

def scribble_circle(cx, cy, rx, ry, n=90, wob=0.04, seed=1):
    rng = np.random.default_rng(seed)
    ph = rng.random() * 6.28
    pts = []
    for i in range(int(n * 1.12)):
        t = ph + 2 * math.pi * i / n
        k = 1 + wob * math.sin(t * 3 + seed) + 0.03 * (i / n)
        pts.append((cx + math.cos(t) * rx * k, cy + math.sin(t) * ry * k))
    return pts

def squiggle(x0, x1, y, amp, seed=2):
    n = 30
    return [(x0 + (x1 - x0) * i / n, y + amp * math.sin(i * 1.3 + seed)) for i in range(n + 1)]


# ------------------------------------------------------------------ backgrounds
PROC_BG = {"auto", "paper", "dark", "grid", "white", "crumple", "kraft", "mat", "chalk"}

def is_proc_bg(name):
    return name in PROC_BG

def procedural_bg(kind, W, H, look):
    """Procedural surface. `auto` follows the style's `bg_kind`; the collage surfaces (cream fibre paper,
    graph paper, crumpled white, kraft, cutting mat, chalkboard) live in collage.py."""
    import collage
    if kind == "auto" and look.get("bg_kind"):
        kind = look["bg_kind"]
    if kind in collage.KINDS:
        return collage.background(kind, W, H, look)
    return _legacy_bg(kind, W, H, look)

def _legacy_bg(kind, W, H, look):
    rng = np.random.default_rng(11)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2))
    base = np.array(look["bg"], np.float32)
    if kind in ("paper", "auto") and look.get("paper"):
        shade = 1 - 0.08 * np.clip(r - 0.35, 0, None)
        fib = rng.normal(0, 3.2, (H // 3 + 1, W // 3 + 1)).repeat(3, 0).repeat(3, 1)[:H, :W]
        img = base * shade[..., None] + fib[..., None]
        if look.get("dots"):   # subtle dot grid: gives sticker layouts a designed surface instead of blank paper
            step = int(min(W, H) / 18)
            r = max(2, step // 16)
            m = (((xx.astype(int) + step // 2) % step) < r) & (((yy.astype(int) + step // 2) % step) < r)
            img = img - m[..., None] * 26
    elif kind in ("grid", "auto") and look.get("grid"):
        img = base * (1 - 0.15 * np.clip(r - 0.2, 0, None))[..., None]
        step = int(W / 32)
        dots = ((xx.astype(int) % step < 2) & (yy.astype(int) % step < 2))
        img = img + dots[..., None] * 22
    else:  # dark / noir
        shade = 1.25 - 0.55 * np.clip(r, 0, 1.3)
        img = base * shade[..., None] + rng.normal(0, 2.0, (H, W))[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


# ------------------------------------------------------------------ creative text boxes
def gradient_fill(im, c1, c2):
    """Re-colour every opaque pixel of a text sprite with a vertical gradient c1 -> c2."""
    a = im.getchannel("A")
    g = np.linspace(0, 1, im.height, dtype=np.float32)[:, None, None]
    grad = (np.array(c1, np.float32) * (1 - g) + np.array(c2, np.float32) * g)
    grad = np.repeat(grad, im.width, axis=1).astype(np.uint8)
    out = Image.fromarray(grad, "RGB").convert("RGBA")
    out.putalpha(a)
    return out

def _jagged(w, h, amp, seed):
    rng = np.random.default_rng(seed)
    top = [(x, amp * rng.random()) for x in np.linspace(0, w, 28)]
    bot = [(x, h - amp * rng.random()) for x in np.linspace(w, 0, 28)]
    return top + bot

BLOCK_PALETTE = [((94, 58, 36), (255, 255, 255)), ((255, 228, 0), (94, 58, 36)), ((255, 255, 255), (94, 58, 36)),
                 ((24, 22, 20), (255, 228, 0))]

def _grain(im, seed, amp=5):
    """Faint print grain on a flat sprite (keeps flat colour from looking like a vector fill)."""
    rng = np.random.default_rng(zlib.crc32(f"g{seed}{im.size}".encode()))
    n = rng.normal(0, amp, (im.height, im.width, 1)).astype(np.float32)
    a = np.asarray(im).astype(np.float32)
    a[..., :3] = np.clip(a[..., :3] + n, 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")

def text_box(text, style, look, size, max_w, S, ink=None, variant=0):
    """One keyword/label in one of 13 designed treatments. Returns an RGBA sprite."""
    text = sanitize_scene_text(text)
    ink = ink or look["ink"]
    a1, a2 = tuple(look["accent"]), tuple(look["accent2"])
    if style == "strip":      # highlighter strip + serif: the Vox / magazine title card
        t, _ = text_block(text, "serif", size * 1.1, (22, 20, 18), max_w - size * 1.2, max_lines=2, align="center",
                          accent=tuple(look["accent3"]), alt=a1)
        t = trim(t)
        w, h = int(t.width + size * 1.1), int(t.height + size * 0.42)
        im = Image.new("RGBA", (w, h), a2 + (255,))
        im.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
        return _grain(im, text, 4)
    if style == "plate":      # flat caption-style plate (mustard block, dark text)
        t, _ = text_block(text, "headline", size, readable_on(a2), max_w - size, max_lines=2, align="center")
        t = trim(t)
        im = Image.new("RGBA", (int(t.width + size * 0.9), int(t.height + size * 0.4)), a2 + (255,))
        im.alpha_composite(t, ((im.width - t.width) // 2, (im.height - t.height) // 2))
        return _grain(im, text, 3)
    if style == "note":       # thin paper annotation label (white translucent, serif)
        t, _ = text_block(text, "serif_reg", size * 0.92, (40, 38, 36), max_w - size, max_lines=2, align="center")
        t = trim(t)
        w, h = int(t.width + size * 0.9), int(t.height + size * 0.5)
        im = Image.new("RGBA", (w, h), (255, 255, 255, 226))
        ImageDraw.Draw(im).rectangle([0, 0, w - 1, h - 1], outline=(206, 200, 188, 255), width=max(1, int(S)))
        im.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
        return shadow(im, blur=int(5 * S), dy=int(3 * S), alpha=0.22)
    if style == "block":      # big rounded-bold type on a colour block (flat-lay desk titles)
        bgc, fgc = (look.get("blocks") or BLOCK_PALETTE)[variant % len(look.get("blocks") or BLOCK_PALETTE)]
        t, _ = text_block(text, "round", size * 1.45, fgc, max_w - size * 1.4, max_lines=2, align="center")
        t = trim(t)
        im = Image.new("RGBA", (int(t.width + size * 1.1), int(t.height + size * 0.7)), tuple(bgc) + (255,))
        im.alpha_composite(t, ((im.width - t.width) // 2, (im.height - t.height) // 2))
        im = _grain(im, text, 4)
        tilt = (-3.0, 2.0, -1.5, 3.0)[variant % 4]
        return shadow(im.rotate(tilt, expand=True, resample=Image.BICUBIC), blur=int(9 * S), dy=int(7 * S), alpha=0.38)
    if style == "ransom":
        import collage
        return collage.ransom(text, size, look, S, seed=variant)
    if style == "tag":
        t, inf = text_block(text, "headline", size, readable_on(a1), max_w - size * 1.6, max_lines=2)
        t = trim(t)
        h, w = int(t.height + size * 0.55), int(t.width + size * 1.4)
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        g = ImageDraw.Draw(im)
        g.polygon([(0, 0), (w - h * 0.42, 0), (w, h / 2), (w - h * 0.42, h), (0, h)], fill=a1 + (255,))
        r = h * 0.11
        g.ellipse([w - h * 0.42 - r, h / 2 - r, w - h * 0.42 + r, h / 2 + r], fill=(0, 0, 0, 0))
        im.alpha_composite(t, (int(size * 0.4), (h - t.height) // 2))
        return shadow(im.rotate(-2, expand=True, resample=Image.BICUBIC), blur=int(8 * S), dy=int(6 * S), alpha=0.45)
    if style == "sticky":
        t, _ = text_block(text, "hand", size * 1.05, (40, 36, 30), min(max_w, size * 9) - size, max_lines=3, align="center")
        t = trim(t)
        side = int(max(t.width, t.height) + size * 1.2)
        im = Image.new("RGBA", (side, int(side * 0.86)), (255, 232, 120, 255))
        sh = np.linspace(0, 22, im.height, dtype=np.float32)[:, None]
        arr = np.array(im).astype(np.float32); arr[..., :3] -= sh[..., None]
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        im.alpha_composite(t, ((im.width - t.width) // 2, (im.height - t.height) // 2))
        tp = _tape(im.width * 0.4, max(16, im.width * 0.09), 2)
        big = Image.new("RGBA", (im.width, im.height + tp.height // 2), (0, 0, 0, 0))
        big.alpha_composite(im, (0, tp.height // 2)); big.alpha_composite(tp, ((im.width - tp.width) // 2, 0))
        return shadow(big.rotate(-3, expand=True, resample=Image.BICUBIC), blur=int(12 * S), dy=int(10 * S), alpha=0.4)
    if style == "torn":
        t, _ = text_block(text, "headline", size, (30, 27, 24), max_w - size, max_lines=2)
        t = trim(t)
        w, h = int(t.width + size * 1.0), int(t.height + size * 0.8)
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(im).polygon(_jagged(w, h, size * 0.14, len(text)), fill=(244, 238, 222, 255))
        im.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
        return shadow(im.rotate(1.5, expand=True, resample=Image.BICUBIC), blur=int(9 * S), dy=int(7 * S), alpha=0.5)
    if style == "neon":
        t, _ = text_block(text, "headline", size, (255, 255, 255), max_w - size, max_lines=2)
        t = trim(t)
        pad = int(size * 0.7)
        w, h = t.width + pad * 2, t.height + int(pad * 1.2)
        im = rounded(w, h, int(size * 0.3), (8, 8, 12, 205), outline=a2 + (255,), width=max(2, int(3 * S)))
        glow = Image.new("RGBA", t.size, a2 + (0,)); glow.putalpha(t.getchannel("A").filter(ImageFilter.GaussianBlur(size * 0.18)))
        for _ in range(2):
            im.alpha_composite(glow, ((w - t.width) // 2, (h - t.height) // 2))
        im.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
        return im
    if style == "label":
        role = "headline" if DEV.search(text) else "mono"
        t, _ = text_block(text, role, size * (1.0 if role == "headline" else 0.9), (245, 245, 245), max_w - size,
                          max_lines=1, upper=True, tracking=0.04)
        t = trim(t)
        w, h = int(t.width + size * 1.0), int(t.height + size * 0.6)
        im = rounded(w, h, int(size * 0.08), (22, 22, 24, 255))
        g = ImageDraw.Draw(im)
        g.line([(0, 3), (w, 3)], fill=(60, 60, 64, 255), width=2)
        im.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
        return shadow(im.rotate(-1, expand=True, resample=Image.BICUBIC), blur=int(6 * S), dy=int(5 * S), alpha=0.5)
    if style == "marker":
        t, _ = text_block(text, "headline", size, readable_on(a2), max_w - size, max_lines=2)
        t = trim(t)
        w, h = int(t.width + size * 0.7), int(t.height + size * 0.5)
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        g = ImageDraw.Draw(im)
        g.polygon([(size * 0.1, h * 0.12), (w, 0), (w - size * 0.12, h * 0.9), (0, h)], fill=a2 + (235,))
        im.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
        return im
    if style == "outline":
        t, _ = text_block(text, "impact", size * 1.25, (255, 255, 255), max_w, max_lines=2,
                          stroke=max(3, int(size * 0.09)), stroke_color=a1)
        return shadow(trim(t), blur=int(8 * S), dy=int(5 * S), alpha=0.6)
    # pill (default)
    return pill(text, "headline", size, readable_on(a2), a2 + (255,), max_w, radius=int(size * 0.22))


def strip_title(text, sub, look, size, max_w, S, ink=None):
    """Highlighter-strip headline with an optional serif sub-line beneath it (Porsche 356 / $3,750)."""
    strip = text_box(text, "strip", look, size, max_w, S, ink=ink)
    if not sub:
        return strip
    st, _ = text_block(sub, "serif_reg", size * 0.46, ink or look["ink"], max_w, max_lines=2, align="center")
    st = trim(st)
    gap = int(size * 0.22)
    out = Image.new("RGBA", (max(strip.width, st.width), strip.height + gap + st.height), (0, 0, 0, 0))
    out.alpha_composite(strip, ((out.width - strip.width) // 2, 0))
    out.alpha_composite(st, ((out.width - st.width) // 2, strip.height + gap))
    return out
