#!/usr/bin/env python3
"""Render several text options x several styles on the SAME art, as one comparison sheet.

  python3 text_variants.py art.png --texts "FAS GAYA" "Rs 1 LAKH GAYA" "KYA MILA?" \
      --styles clean glow glass --hero-words "" LAKH "" -o text_sheet.png

Also writes <out>_phone.png: every option at real feed size (210 px wide, shown at 2x) with the
video-length badge, so you can pick the text that still reads in one second.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw

from thumbnail import DEVANAGARI_FONT, STYLES, add_badge, cover, has_devanagari, load_font, render_text

CW, CH, GAP, LABEL = 420, 236, 10, 22


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input")
    p.add_argument("--texts", nargs="+", required=True)
    p.add_argument("--styles", nargs="+", choices=STYLES, default=["box", "clean", "glow"])
    p.add_argument("--hero-words", nargs="*", default=[], help="one per text, use \"\" for none")
    p.add_argument("--position", default="top")
    p.add_argument("--color", default=None)
    p.add_argument("--hero-color", default=None)
    p.add_argument("--bar-color", default="#E00000")
    p.add_argument("-o", "--output", default="text_sheet.png")
    a = p.parse_args()

    art = cover(Image.open(a.input).convert("RGB"), 1280, 720)
    font = load_font(None, 13)
    cols, rows = len(a.styles), len(a.texts)
    sheet = Image.new("RGB", (GAP + cols * (CW + GAP), GAP + rows * (CH + LABEL + GAP)), (18, 18, 18))
    d = ImageDraw.Draw(sheet)
    phone_cards = []
    for r, text in enumerate(a.texts):
        hero = a.hero_words[r] if r < len(a.hero_words) and a.hero_words[r] else None
        for c, style in enumerate(a.styles):
            img, notes = render_text(art, text, a.position, style, a.color, "#000000", None, None,
                                     hero, a.hero_color, a.bar_color, -3 if style == "sticker" else 0)
            x, y = GAP + c * (CW + GAP), GAP + r * (CH + LABEL + GAP)
            sheet.paste(img.resize((CW, CH), Image.LANCZOS), (x, y))
            lab_font = load_font(DEVANAGARI_FONT, 15) if has_devanagari(text) else font
            d.text((x, y + CH + 3), f"{text}  |  {style}" + ("  (!)" if notes else ""), font=lab_font,
                   fill=(235, 235, 235))
            phone_cards.append(add_badge(img.resize((210, 118), Image.LANCZOS)))
    out = Path(a.output)
    sheet.save(out)

    pw = GAP + cols * (210 + GAP)
    ph = GAP + rows * (118 + GAP)
    phone = Image.new("RGB", (pw, ph), (15, 15, 15))
    for i, card in enumerate(phone_cards):
        phone.paste(card, (GAP + (i % cols) * (210 + GAP), GAP + (i // cols) * (118 + GAP)))
    phone = phone.resize((phone.width * 2, phone.height * 2), Image.NEAREST)
    pp = out.with_name(f"{out.stem}_phone{out.suffix}")
    phone.save(pp)
    print(f"wrote {out} and {pp}: rows = texts, columns = styles {', '.join(a.styles)}")


if __name__ == "__main__":
    main()
