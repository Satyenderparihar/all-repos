#!/usr/bin/env python3
"""Crop art to a 16:9 thumbnail, add bold text in several styles, and render a phone-size preview.

Examples:
  python3 thumbnail.py art.png out.png --text "FAS GAYA" --preview
  python3 thumbnail.py art.png out.png --text "Rs 1 LAKH GAYA" --hero-word LAKH --style bar --position top-left
  python3 thumbnail.py art.png out.png --text "सच या झूठ?" --style sticker --rotate -4
MODERN styles (default): clean, glow, glass, stack (adds --label pill), behind (needs --mask of the subject), box (hero word in a solid color box + optional --label badge, like top creator thumbnails).
Legacy styles: classic (thick stroke), bar, sticker. Use only when the user asks for the old look.
Default output is 4K (3840x2160). --upload also writes a JPG under 2 MB for YouTube.
Text never lands on the bottom-right corner (YouTube's duration badge): it is nudged away automatically.
"""
import argparse
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

FONT_DIR = Path(__file__).resolve().parent / "fonts"
DEVANAGARI_FONT = (
    str(FONT_DIR / "mukta_Mukta-ExtraBold.ttf") if (FONT_DIR / "mukta_Mukta-ExtraBold.ttf").exists()
    else "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-ExtraBold.ttf"
)
HINDI_CANDIDATES = [
    str(FONT_DIR / "mukta_Mukta-ExtraBold.ttf"),
    "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-ExtraBold.ttf",
    "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-Bold.ttf",
    "/data/user/0/com.termux/files/home/.fonts/hindi/Khand-Bold.ttf",
    str(FONT_DIR / "hind_Hind-Bold.ttf"),
    "/data/user/0/com.termux/files/home/.fonts/hindi/NotoSansDevanagari-VF.ttf",
]
MODERN_FONT = str(FONT_DIR / "poppins_Poppins-Bold.ttf")  # Latin + Devanagari + rupee sign
FONT_CANDIDATES = [
    str(FONT_DIR / "anton_Anton-Regular.ttf"), str(FONT_DIR / "bebasneue_BebasNeue-Regular.ttf"),
    "Anton-Regular.ttf", "Impact.ttf", "impact.ttf", "Montserrat-Black.ttf",
    "/System/Library/Fonts/Supplemental/Impact.ttf",
    "C:/Windows/Fonts/impact.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "DejaVuSans-Bold.ttf", "Arial Bold.ttf", "arialbd.ttf",
]
PRESETS = {
    "4k": "3840x2160", "short4k": "2160x3840", "shorts": "1080x1920",
    "youtube": "1280x720", "roblox": "1920x1080", "steam-capsule": "1232x706",
    "steam-header": "920x430", "itch": "630x500", "social": "1600x900",
}
POSITIONS = ["top", "bottom", "left", "right", "center", "top-left", "top-right", "bottom-left"]
SIDE_POSITIONS = {"left", "right", "top-left", "top-right", "bottom-left"}
MODERN = ["clean", "glow", "glass", "stack", "behind", "box"]
LEGACY = ["classic", "bar", "sticker"]
STYLES = MODERN + LEGACY


def load_font(path, size, text=None):
    cands = [path] if path else []
    if text and has_devanagari(text):
        cands.extend(HINDI_CANDIDATES)
    cands.extend(FONT_CANDIDATES)
    for name in cands:
        try:
            return ImageFont.truetype(name, size)
        except (OSError, Exception):
            continue
    if path and path not in FONT_CANDIDATES:
        for alt in HINDI_CANDIDATES:
            try:
                return ImageFont.truetype(alt, size)
            except Exception:
                pass
    return ImageFont.load_default(size)


def cover(img, w, h):
    scale = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    left, top = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((left, top, left + w, top + h))


def add_badge(img, text="12:34"):
    """Draw a YouTube-style video length badge in the bottom-right corner."""
    draw = ImageDraw.Draw(img)
    font = load_font(None, max(9, img.height // 9))
    left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
    pad, margin = max(2, img.height // 40), max(3, img.height // 25)
    x1, y1 = img.width - margin, img.height - margin
    x0, y0 = x1 - (right - left) - 2 * pad, y1 - (bottom - top) - 2 * pad
    draw.rounded_rectangle((x0, y0, x1, y1), radius=pad, fill=(0, 0, 0))
    draw.text((x0 + pad - left, y0 + pad - top), text, font=font, fill=(255, 255, 255))
    return img


def has_devanagari(text):
    return any("\u0900" <= ch <= "\u097f" for ch in text)


def _near(c1, c2, tol=140):
    a = [int(c1.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    b = [int(c2.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    return sum(abs(x - y) for x, y in zip(a, b)) < tol


def _clean(word):
    return "".join(ch for ch in word if ch.isalnum()).lower()


def _split_lines(meas, words, font, max_w):
    """One line if it fits, otherwise the most balanced 2-line split, otherwise 2 lines anyway."""
    def width(ws):
        return meas.textlength(" ".join(ws), font=font)
    if width(words) <= max_w or len(words) == 1:
        return [words]
    best = min(range(1, len(words)), key=lambda i: max(width(words[:i]), width(words[i:])))
    return [words[:best], words[best:]]


def build_block(text, font_path, size, max_w, style="classic", color="#FFFFFF", stroke="#000000",
                hero_word=None, hero_color="#FFE600", bar_color="#E00000", shadow=True):
    """Return (RGBA text block, final font size)."""
    dev = has_devanagari(text)
    words = text.split() if dev else text.upper().split()
    hero = _clean(hero_word) if hero_word else None
    meas = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    while True:
        font = load_font(font_path, size)
        lines = _split_lines(meas, words, font, max_w)
        widest = max(meas.textlength(" ".join(l), font=font) for l in lines)
        if widest <= max_w or size <= 24:
            break
        size = round(size * 0.92)

    space = meas.textlength(" ", font=font)
    line_h = round(size * (1.3 if dev else 1.08))
    stroke_w = {"classic": max(3, size // 11), "bar": max(2, size // 32), "sticker": 0}[style]
    pad_x = round(size * 0.28) if style in ("bar", "sticker") else 0
    margin = stroke_w * 2 + round(size * 0.12) + pad_x
    widths = [sum(meas.textlength(w, font=font) for w in l) + space * (len(l) - 1) for l in lines]
    bw, bh = round(max(widths) + 2 * margin), round(len(lines) * line_h + 2 * margin)

    block = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(block)
    fill_default = "#111111" if style == "sticker" else color
    hero_fill = hero_color if style != "sticker" else "#D40000"
    if style == "bar" and _near(hero_fill, bar_color):  # keep the hero word visible on the bar
        hero_fill = "#FFFFFF" if not _near(color, "#FFFFFF") else "#FFE600"

    if style == "sticker":
        o = max(4, size // 12)
        d.rounded_rectangle((o, o, bw - o, bh - o), radius=round(size * 0.18), fill="#FFFFFF",
                            outline="#000000", width=o)

    for i, (ws, lw) in enumerate(zip(lines, widths)):
        cy = margin + i * line_h + line_h / 2
        x = (bw - lw) / 2
        if style == "bar":
            d.rounded_rectangle((x - pad_x, cy - line_h * 0.48, x + lw + pad_x, cy + line_h * 0.48),
                                radius=round(size * 0.12), fill=bar_color)
        for w in ws:
            is_hero = hero and _clean(w) == hero
            d.text((x, cy), w, font=font, anchor="lm", fill=hero_fill if is_hero else fill_default,
                   stroke_width=stroke_w, stroke_fill=stroke)
            x += meas.textlength(w, font=font) + space

    if shadow and style != "sticker":
        off = max(3, size // 14)
        sh = Image.new("RGBA", (bw + off * 2, bh + off * 2), (0, 0, 0, 0))
        mask = block.getchannel("A").point(lambda v: int(v * 0.65))
        sh.paste((0, 0, 0, 255), (off, off), mask)
        sh = sh.filter(ImageFilter.GaussianBlur(off))
        out = Image.new("RGBA", sh.size, (0, 0, 0, 0))
        out.alpha_composite(sh)
        out.alpha_composite(block, (0, 0))
        return out, size
    return block, size



# ---------------------------------------------------------------- modern text engine (v3.1)
def _rgb(hexc):
    h = hexc.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _shade(hexc, f):
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(c * f))) for c in _rgb(hexc))


def _tint(mask, color, alpha, blur, dx=0, dy=0):
    """Colored, blurred copy of a mask (used for shadows and glows)."""
    m = ImageChops.offset(mask, dx, dy) if (dx or dy) else mask
    if blur:
        m = m.filter(ImageFilter.GaussianBlur(blur))
    m = m.point(lambda v: min(255, int(v * alpha)))
    layer = Image.new("RGBA", mask.size, _rgb(color) + (0,))
    layer.putalpha(m)
    return layer


def _gradient_fill(size, top, bottom, mask):
    grad = Image.linear_gradient("L").resize(size)
    fill = Image.composite(Image.new("RGB", size, _rgb(bottom)), Image.new("RGB", size, _rgb(top)), grad)
    out = fill.convert("RGBA")
    out.putalpha(mask)
    return out


def _draw_tracked(draw, x, cy, word, font, tracking, fill, dev, anchor="lm"):
    if dev or tracking == 0:
        draw.text((x, cy), word, font=font, anchor=anchor, fill=fill)
        return x + draw.textlength(word, font=font)
    for ch in word:
        draw.text((x, cy), ch, font=font, anchor=anchor, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x - tracking


def _word_w(meas, word, font, tracking, dev):
    if dev or tracking == 0:
        return meas.textlength(word, font=font)
    return sum(meas.textlength(ch, font=font) for ch in word) + tracking * (len(word) - 1)


def label_pill(label, size, accent):
    """Small glass pill with a colored dot and letter-spaced caps: replaces the old red/green stickers."""
    dev = has_devanagari(label)
    lab = label if dev else label.upper()
    fs = max(22, round(size * 0.27))
    font = load_font(MODERN_FONT, fs)
    meas = ImageDraw.Draw(Image.new("L", (1, 1)))
    track = 0 if dev else round(fs * 0.16)
    tw = _word_w(meas, lab, font, track, dev)
    padx, pady = round(fs * 0.85), round(fs * 0.5)
    dot = round(fs * 0.36)
    w = round(tw + 2 * padx + dot + fs * 0.45)
    h = round(fs * 1.25 + 2 * pady)
    scale = 3  # supersample for smooth edges
    pill = Image.new("RGBA", (w * scale, h * scale), (0, 0, 0, 0))
    d = ImageDraw.Draw(pill)
    bw = max(2, fs // 12) * scale
    d.rounded_rectangle((0, 0, w * scale - 1, h * scale - 1), radius=h * scale // 2, fill=(8, 8, 12, 150),
                        outline=(255, 255, 255, 215), width=bw)
    cx, cy = padx * scale, h * scale // 2
    d.ellipse((cx - dot * scale // 2, cy - dot * scale // 2, cx + dot * scale // 2, cy + dot * scale // 2),
              fill=_rgb(accent) + (255,))
    pill = pill.resize((w, h), Image.LANCZOS)
    d2 = ImageDraw.Draw(pill)
    _draw_tracked(d2, padx + dot + fs * 0.45, h / 2, lab, font, track, (255, 255, 255, 255), dev)
    return pill


def label_badge(label, size, c1, c2):
    """Solid colored italic badge with black heavy text (like the 'AUTOMATION' tag in top creator thumbnails)."""
    dev = has_devanagari(label)
    lab = label if dev else label.upper()
    fs = max(26, round(size * 0.36))
    font = load_font(MODERN_FONT, fs)
    meas = ImageDraw.Draw(Image.new("L", (1, 1)))
    track = 0 if dev else round(fs * 0.04)
    tw = _word_w(meas, lab, font, track, dev)
    padx, pady = round(fs * 0.7), round(fs * 0.42)
    cap = -font.getbbox("H", anchor="ls")[1]
    w = round(tw + 2 * padx)
    h = round(cap + 2 * pady)
    ss = 3
    big = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
    mask = Image.new("L", (w * ss, h * ss), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w * ss - 1, h * ss - 1), radius=round(h * ss * 0.28), fill=255)
    big.alpha_composite(_gradient_fill((w * ss, h * ss), c1, c2, mask))
    td = ImageDraw.Draw(big)
    _draw_tracked(td, padx * ss, (pady + cap) * ss, lab, load_font(DEVANAGARI_FONT if dev else MODERN_FONT, fs * ss, text=lab), track * ss,
                  (12, 12, 12, 255), dev, anchor="ls")
    badge = big.resize((w, h), Image.LANCZOS)
    if not dev:  # slight italic slant
        sh = 0.16
        badge = badge.transform((w + round(h * sh), h), Image.AFFINE, (1, sh, -h * sh, 0, 1, 0), resample=Image.BICUBIC)
    glow = Image.new("RGBA", (badge.width + 40, badge.height + 40), (0, 0, 0, 0))
    shadow = _tint(badge.getchannel("A").crop((0, 0, badge.width, badge.height)).resize(glow.size), "#000000", 0.5, 8, 0, 6)
    out = Image.new("RGBA", glow.size, (0, 0, 0, 0))
    out.alpha_composite(shadow)
    out.alpha_composite(badge, (20, 20))
    return out


def modern_block(text, font_path, size, max_w, style, color, hero_word, hero_c1, hero_c2, label=None,
                 label_style=None, label_pos=None, max_lines=None):
    """Return (RGBA block, final size, text bbox inside block). No outline: soft shadow, gradient hero, glow.
    Style 'box': hero word sits in a solid rounded color box with black text (highlight look)."""
    dev = has_devanagari(text)
    words = text.split() if dev else text.upper().split()
    hero = _clean(hero_word) if hero_word else None
    box = style == "box" and bool(hero)
    meas = ImageDraw.Draw(Image.new("L", (1, 1)))
    bp = 0

    def lines_for(font, tr):
        space = meas.textlength(" ", font=font) * (1.0 if box else 0.85)

        def width(ws):
            extra = sum(2 * bp for w in ws if box and _clean(w) == hero)
            return sum(_word_w(meas, w, font, tr, dev) for w in ws) + space * (len(ws) - 1) + extra
        if len(words) == 1 or max_lines == 1 or width(words) <= max_w:
            return [words], space, width
        best = min(range(1, len(words)), key=lambda i: max(width(words[:i]), width(words[i:])))
        return [words[:best], words[best:]], space, width

    while True:
        font = load_font(font_path, size)
        tr = 0 if dev else -round(size * 0.02)
        bp = round(size * 0.26) if box else 0
        lines, space, width = lines_for(font, tr)
        if max(width(l) for l in lines) <= max_w or size <= 24:
            break
        size = round(size * 0.92)

    line_h = round(size * (1.38 if dev else 1.1))
    if box:
        line_h = round(size * 1.45)
    margin = round(size * 0.65)
    widths = [width(l) for l in lines]
    bw, bh = round(max(widths) + 2 * margin), round(len(lines) * line_h + 2 * margin)
    base_mask, hero_mask = Image.new("L", (bw, bh), 0), Image.new("L", (bw, bh), 0)
    box_mask, box_text = Image.new("L", (bw * 2, bh * 2), 0), Image.new("L", (bw, bh), 0)
    db, dh, dbx, dbt = (ImageDraw.Draw(base_mask), ImageDraw.Draw(hero_mask),
                        ImageDraw.Draw(box_mask), ImageDraw.Draw(box_text))
    cap = -font.getbbox("H", anchor="ls")[1]
    for i, (ws, lw) in enumerate(zip(lines, widths)):
        cy = margin + i * line_h + line_h / 2
        x = (bw - lw) / 2
        base_y = cy + cap / 2
        for w in ws:
            is_hero = bool(hero) and _clean(w) == hero
            if box and is_hero:
                ww = _word_w(meas, w, font, tr, dev)
                padv = size * 0.20
                dbx.rounded_rectangle(((x) * 2, (base_y - cap - padv) * 2, (x + ww + 2 * bp) * 2, (base_y + padv) * 2),
                                      radius=round(size * 0.20 * 2), fill=255)
                x = _draw_tracked(dbt, x + bp, base_y, w, font, tr, 255, dev, anchor="ls") + bp + space
            elif box:
                x = _draw_tracked(db, x, base_y, w, font, tr, 255, dev, anchor="ls") + space
            else:
                x = _draw_tracked(dh if is_hero else db, x, cy, w, font, tr, 255, dev) + space
    box_mask = box_mask.resize((bw, bh), Image.LANCZOS)
    total = ImageChops.lighter(ImageChops.lighter(base_mask, hero_mask), box_mask)
    tb = total.getbbox() or (margin, margin, bw - margin, bh - margin)

    block = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    glow_strength = {"clean": 0.30, "glow": 1.0, "glass": 0.25, "stack": 0.45, "behind": 0.25, "box": 0.35}.get(style, 0.3)
    block.alpha_composite(_tint(total, "#000000", 0.55, size * 0.055, 0, round(size * 0.04)))
    block.alpha_composite(_tint(total, "#000000", 0.50, size * 0.012, 0, round(size * 0.012)))
    if box:
        block.alpha_composite(_tint(box_mask, hero_c1, 0.9 * glow_strength, size * 0.16))
    elif hero:
        block.alpha_composite(_tint(hero_mask, hero_c1, 0.85 * glow_strength, size * 0.10))
        block.alpha_composite(_tint(hero_mask, hero_c2, 0.55 * glow_strength, size * 0.26))
    elif style == "glow":
        block.alpha_composite(_tint(total, hero_c1, 0.55, size * 0.12))
    block.alpha_composite(_gradient_fill((bw, bh), color, _shade(color, 0.86), base_mask))
    if box:
        block.alpha_composite(_gradient_fill((bw, bh), hero_c1, hero_c2, box_mask))
        block.alpha_composite(_gradient_fill((bw, bh), "#0A0A0A", "#1C1C1C", box_text))
    elif hero:
        block.alpha_composite(_gradient_fill((bw, bh), hero_c1, hero_c2, hero_mask))

    if label and style in ("stack", "box"):
        ls = label_style or ("badge" if style == "box" else "pill")
        tag = label_badge(label, size, hero_c1, hero_c2) if ls == "badge" else label_pill(label, size, hero_c1)
        pos = label_pos or ("below" if ls == "badge" else "above")
        gap = round(size * 0.10) if ls == "badge" else round(size * 0.16)
        canvas_w = max(bw, tag.width + 4)
        ox = (canvas_w - bw) // 2
        cx = ox + (tb[0] + tb[2]) // 2
        if pos == "above":
            top = tb[1] - gap - tag.height
            shift = max(0, -top)
            canvas = Image.new("RGBA", (canvas_w, bh + shift), (0, 0, 0, 0))
            canvas.alpha_composite(block, (ox, shift))
            canvas.alpha_composite(tag, (max(0, cx - tag.width // 2), top + shift))
            tb = (tb[0] + ox, min(top + shift, tb[1] + shift), tb[2] + ox, tb[3] + shift)
        else:
            top = tb[3] + gap
            extra = max(0, top + tag.height - bh)
            canvas = Image.new("RGBA", (canvas_w, bh + extra), (0, 0, 0, 0))
            canvas.alpha_composite(block, (ox, 0))
            tx = max(0, min(canvas_w - tag.width, (ox + tb[2] - tag.width) if ls == "badge" else cx - tag.width // 2))
            canvas.alpha_composite(tag, (tx, top))
            tb = (tb[0] + ox, tb[1], max(tb[2] + ox, tx + tag.width), top + tag.height)
        block = canvas
    return block, size, tb


def _underlay(img, x, y, tb, style, size):
    """Soft scrim (clean/glow/stack) or frosted-glass panel (glass) under the text for guaranteed contrast."""
    w, h = img.size
    x0, y0, x1, y1 = x + tb[0], y + tb[1], x + tb[2], y + tb[3]
    if style == "glass":
        px, py = round(size * 0.40), round(size * 0.24)
        box = (max(0, x0 - px), max(0, y0 - py), min(w, x1 + px), min(h, y1 + py))
        crop = img.crop(box).filter(ImageFilter.GaussianBlur(size * 0.14))
        crop = Image.blend(crop, Image.new("RGB", crop.size, (6, 8, 12)), 0.38)
        crop = Image.blend(crop, Image.new("RGB", crop.size, (255, 255, 255)), 0.05)
        ss = 3
        m = Image.new("L", (crop.width * ss, crop.height * ss), 0)
        r = round(size * 0.30) * ss
        ImageDraw.Draw(m).rounded_rectangle((0, 0, m.width - 1, m.height - 1), radius=r, fill=255)
        m = m.resize(crop.size, Image.LANCZOS)
        out = img.convert("RGBA")
        out.paste(crop, box[:2], m)
        ring = Image.new("RGBA", (crop.width * ss, crop.height * ss), (0, 0, 0, 0))
        ImageDraw.Draw(ring).rounded_rectangle((0, 0, ring.width - 1, ring.height - 1), radius=r,
                                               outline=(255, 255, 255, 95), width=max(2, round(size * 0.02)) * ss)
        out.alpha_composite(ring.resize(crop.size, Image.LANCZOS), box[:2])
        return out.convert("RGB")
    if style in ("behind", "box"):
        return img
    pad = round(size * 0.5)
    box = (max(0, x0 - pad), max(0, y0 - pad), min(w, x1 + pad), min(h, y1 + pad))
    m = Image.new("L", (box[2] - box[0], box[3] - box[1]), 0)
    ImageDraw.Draw(m).ellipse((pad * 0.25, pad * 0.25, m.width - pad * 0.25, m.height - pad * 0.25), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(size * 0.30)).point(lambda v: int(v * 0.42))
    out = img.convert("RGBA")
    dark = Image.new("RGBA", m.size, (0, 0, 0, 0))
    dark.putalpha(m)
    out.alpha_composite(dark, box[:2])
    return out.convert("RGB")


def render_text(img, text, position="top", style="clean", color=None, stroke="#000000",
                font_path=None, font_size=None, hero_word=None, hero_color=None,
                bar_color="#E00000", rotate=0, shadow=True, hero_color2=None, label=None, mask=None,
                label_style=None, label_pos=None, lines=None):
    """Draw text on an RGB image. Returns (image, notes). Avoids YouTube's bottom-right duration badge."""
    w, h = img.size
    notes = []
    modern = style in MODERN
    if modern:
        color = color or "#FFFFFF"
        if style == "box":
            hero_color = hero_color or "#FFE11A"
            hero_color2 = hero_color2 or ("#FFC400" if hero_color == "#FFE11A" else _shade(hero_color, 0.9))
        else:
            hero_color = hero_color or "#FFD23F"
            hero_color2 = hero_color2 or ("#FF7A00" if hero_color == "#FFD23F" else _shade(hero_color, 0.72))
    else:
        color = color or "#FFE600"
        hero_color = hero_color or "#FF2D2D"
    words = text.split()
    if len(words) > 4:
        notes.append("more than 4 words will not read on a phone")
    if style == "behind" and mask is None:
        notes.append("style 'behind' needs --mask (white subject on black); fell back to 'clean'")
        style = "clean"
    if not font_path:
        if has_devanagari(text):
            font_path = DEVANAGARI_FONT
        elif modern:
            font_path = MODERN_FONT
    size = font_size or round(h * (0.30 if style == "behind" else 0.17 if modern else 0.18))
    max_w = w * (0.95 if style == "behind" else (0.57 if style == "box" else 0.52) if position in SIDE_POSITIONS else 0.9)
    if modern:
        if lines is None and style in ("box", "behind"):
            lines = 1
        block, size, tb = modern_block(text, font_path, size, max_w, style, color, hero_word,
                                       hero_color, hero_color2, label, label_style, label_pos, lines)
    else:
        block, size = build_block(text, font_path, size, max_w, style, color, stroke, hero_word,
                                  hero_color, bar_color, shadow)
        tb = (0, 0, block.width, block.height)
    if rotate:
        block = block.rotate(rotate, expand=True, resample=Image.BICUBIC)
        tb = (0, 0, block.width, block.height)
    bw, bh = block.size
    pad = round(h * 0.03) - (tb[1] if modern and not rotate else 0)
    padx = round(h * 0.03) - (tb[0] if modern and not rotate else 0)
    xy = {
        "top": ((w - bw) // 2, pad), "bottom": ((w - bw) // 2, h - round(h * 0.03) - (tb[3] if modern else bh)),
        "left": (padx, (h - bh) // 2), "right": (w - round(h * 0.03) - (tb[2] if modern else bw), (h - bh) // 2),
        "center": ((w - bw) // 2, (h - bh) // 2), "top-left": (padx, pad),
        "top-right": (w - round(h * 0.03) - (tb[2] if modern else bw), pad),
        "bottom-left": (padx, h - round(h * 0.03) - (tb[3] if modern else bh)),
    }[position]
    x, y = xy
    zone_x, zone_y = 0.78 * w, 0.80 * h
    if x + tb[2] > zone_x and y + tb[3] > zone_y:
        if x - (x + tb[2] - zone_x) >= -tb[0]:
            x -= x + tb[2] - zone_x
        else:
            y -= y + tb[3] - zone_y
        notes.append("moved text off the bottom-right corner (video length badge)")
    if size < 0.11 * h:
        notes.append("text is small for phone size: use fewer words or a larger font size")
    x, y = int(x), int(y)
    base = img.convert("RGB")
    out = _underlay(base, x, y, tb, style, size) if modern else base
    out = out.convert("RGBA")
    out.alpha_composite(block, (x, y)) if (x >= 0 and y >= 0) else out.paste(block, (x, y), block)
    out = out.convert("RGB")
    if style == "behind" and mask is not None:
        m = (mask if isinstance(mask, Image.Image) else Image.open(mask)).convert("L").resize(out.size, Image.LANCZOS)
        out = Image.composite(base, out, m)
    return out, notes


# ---------------------------------------------------------------- 4K helpers
def finish_4k(img, grain=2.5):
    """After upscaling: gentle unsharp and a little film grain so the upscale does not look plastic."""
    img = img.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
    if grain:
        a = np.asarray(img).astype(np.float32)
        rng = np.random.default_rng(7)
        noise = rng.normal(0, grain, a.shape[:2])[..., None]
        a = np.clip(a + noise, 0, 255).astype(np.uint8)
        img = Image.fromarray(a)
    return img


def save_upload(img, path, limit=2_000_000):
    """YouTube allows thumbnails up to 2 MB: try full size, then 2560x1440, then 1920x1080."""
    for target in (img.size, (2560, 1440), (1920, 1080)):
        if target[0] > img.width:
            continue
        im = img if target == img.size else img.resize(target, Image.LANCZOS)
        for q in range(95, 64, -5):
            buf = BytesIO()
            im.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
            if buf.tell() <= limit:
                Path(path).write_bytes(buf.getvalue())
                return target, q, buf.tell()
    raise SystemExit("could not fit under 2 MB")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input")
    p.add_argument("output")
    p.add_argument("--size", help="WxH, overrides --preset")
    p.add_argument("--preset", choices=PRESETS, default="4k",
                   help="target size (default 4k): " + ", ".join(f"{k} {v}" for k, v in PRESETS.items()))
    p.add_argument("--text", help="0 to 4 words, e.g. '100 DAYS'")
    p.add_argument("--label", help="tiny pill above the headline (style stack), e.g. 'THE PLACEBO MONEY'")
    p.add_argument("--label-style", choices=["pill", "badge"], help="pill = glass pill; badge = solid italic color tag (default for style box)")
    p.add_argument("--label-pos", choices=["above", "below"], help="where the label sits (badge default below, pill above)")
    p.add_argument("--lines", type=int, choices=[1, 2], help="force 1 or 2 text lines (box and behind default to 1)")
    p.add_argument("--position", choices=POSITIONS, default="top")
    p.add_argument("--style", choices=STYLES, default="clean")
    p.add_argument("--color", help="base text color (default white; classic/bar default yellow)")
    p.add_argument("--stroke", default="#000000", help="legacy styles only")
    p.add_argument("--hero-word", help="one word shown in the hero gradient (number, stake, key word)")
    p.add_argument("--hero-color", help="hero gradient top (modern default gold #FFD23F)")
    p.add_argument("--hero-color2", help="hero gradient bottom (modern default orange #FF7A00)")
    p.add_argument("--bar-color", default="#E00000", help="bar style background")
    p.add_argument("--mask", help="subject mask PNG (white = subject) for style 'behind'")
    p.add_argument("--rotate", type=float, default=0, help="degrees, mainly for legacy sticker")
    p.add_argument("--no-shadow", action="store_true")
    p.add_argument("--font", help="path to a heavy .ttf (default Poppins Bold for modern styles)")
    p.add_argument("--font-size", type=int, help="default is 17%% of the height")
    p.add_argument("--saturation", type=float, default=1.06, help="1.0 leaves color unchanged")
    p.add_argument("--contrast", type=float, default=1.04)
    p.add_argument("--no-grain", action="store_true", help="skip the light film grain on upscaled art")
    p.add_argument("--upload", action="store_true", help="also write <output>_upload.jpg under 2 MB for YouTube")
    p.add_argument("--preview", action="store_true", help="also write <output>_phone.png at feed size")
    a = p.parse_args()

    w, h = (int(v) for v in (a.size or PRESETS[a.preset]).lower().split("x"))
    src = Image.open(a.input).convert("RGB")
    img = cover(src, w, h)
    if w > src.width * 1.15:
        img = finish_4k(img, 0 if a.no_grain else 2.5)
    img = ImageEnhance.Color(img).enhance(a.saturation)
    img = ImageEnhance.Contrast(img).enhance(a.contrast)

    if a.text:
        img, notes = render_text(img, a.text, a.position, a.style, a.color, a.stroke, a.font,
                                 a.font_size, a.hero_word, a.hero_color, a.bar_color, a.rotate,
                                 not a.no_shadow, a.hero_color2, a.label, a.mask,
                                 a.label_style, a.label_pos, a.lines)
        for n in notes:
            print("note:", n)

    out = Path(a.output)
    img.save(out)
    print(f"wrote {out} ({w}x{h})")

    if a.upload:
        up = out.with_name(f"{out.stem}_upload.jpg")
        size, q, nbytes = save_upload(img, up)
        print(f"wrote {up} ({size[0]}x{size[1]}, quality {q}, {nbytes / 1e6:.2f} MB, under YouTube's 2 MB limit)")

    if a.preview:
        small = img.resize((210, round(210 * h / w)), Image.LANCZOS)
        if w >= h:
            add_badge(small)
        phone = small.resize((small.width * 2, small.height * 2), Image.NEAREST)
        prev = out.with_name(f"{out.stem}_phone{out.suffix}")
        phone.save(prev)
        print(f"wrote {prev}: feed size (210 px wide) shown at 2x. Can you read it in 3 seconds?")


if __name__ == "__main__":
    main()
