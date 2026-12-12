#!/usr/bin/env python3
import os, sys, argparse
from PIL import Image, ImageDraw

# --- UNIVERSAL HINDI / DEVANAGARI FONT RESOLVER ---
import os
from PIL import ImageFont

def get_hud_font(size=36, text=""):
    is_hindi = any('\u0900' <= ch <= '\u097f' for ch in str(text or ""))
    candidates = []
    if is_hindi:
        candidates = [
            "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-ExtraBold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-Bold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/Khand-Bold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/NotoSansDevanagari-VF.ttf",
            "/data/user/0/com.termux/files/home/.gemini/config/skills/viral-thumbnail-master/scripts/fonts/mukta_Mukta-ExtraBold.ttf"
        ]
    else:
        candidates = [
            "/data/user/0/com.termux/files/home/.fonts/english/Anton-Regular.ttf",
            "/data/user/0/com.termux/files/home/.fonts/english/LiberationSans-Bold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-ExtraBold.ttf"
        ]
    for c in candidates:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except Exception:
                pass
    return ImageFont.load_default()

def render_badge(output_png, citation="RESERVE BANK ACT // SEC 22"):
    os.makedirs(os.path.dirname(os.path.abspath(output_png)), exist_ok=True)
    img = Image.new("RGBA", (840, 160), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Badge Pill
    draw.rounded_rectangle([10, 10, 830, 150], radius=20, fill=(20, 24, 30, 230), outline=(0, 220, 255, 255), width=4)
    # Verified check circle
    draw.ellipse([35, 35, 115, 115], fill=(0, 200, 100))
    draw.line([(55, 75), (70, 95)], fill=(255, 255, 255), width=6)
    draw.line([(70, 95), (95, 55)], fill=(255, 255, 255), width=6)
    # Text
    draw.text((140, 45), "VERIFIED OFFICIAL SOURCE", fill=(0, 220, 255), font=get_hud_font(26, "VERIFIED"))
    draw.text((140, 85), citation[:36], fill=(255, 255, 255), font=get_hud_font(32, citation))
    img.save(output_png)
    print(f"✅ Academic Forensic Badge Rendered: {output_png}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    parser.add_argument("--citation", "-c", default="RESERVE BANK ACT // SEC 22")
    args = parser.parse_args()
    render_badge(args.output, args.citation)
