#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""viral_textcraft_engine.py:
Master High-CTR Viral Thumbnail Typography & Visual Elements Engine for Satyanarayan Studio.

Implements the 3 signature typography archetypes from top viral creators:
1. 'volumetric_glow': Massive white 3D headline with golden/amber volumetric rim backlight
   + vibrant yellow accent pill badge (e.g. 'AI VIDEO' + '[AUTOMATION]').
2. 'dual_tone_pill': Horizontal split white headline + embedded high-contrast yellow pill
   (e.g. 'Claude Automation' + '[FREE]').
3. 'massive_3d_block': Giant 3D extruded perspective block typography in electric yellow
   with deep multi-layer contact shadows (e.g. 'AI DRAMAS').
4. 'app_squircles': Optional floating 3D glossy app badges with glowing connecting arrow
   (e.g. Google Flow ➔ CapCut).
"""

import os
import sys
import math
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops

_REPO_ROOT = next((p for p in Path(__file__).resolve().parents if (p / "studio.py").exists()), Path(__file__).resolve().parents[4])
_FONTS_DIR = _REPO_ROOT / "📁 🔤 Display Fonts"
_TC_FONTS = _REPO_ROOT / "📁 🧠 Manual Skills Hub" / "📁 🖼️ 01_Thumbnail_Skills" / "03_TextCraft_and_Typography" / "fonts"

FONT_CANDIDATES_ANTON = [
    str(_FONTS_DIR / "english" / "Anton-Regular.ttf"),
    str(_TC_FONTS / "anton_Anton-Regular.ttf"),
    os.path.expanduser("~/.fonts/english/Anton-Regular.ttf"),
]

FONT_CANDIDATES_POPPINS = [
    str(_TC_FONTS / "poppins_Poppins-Bold.ttf"),
    str(_FONTS_DIR / "english" / "Montserrat-Bold.ttf"),
    os.path.expanduser("~/.fonts/english/Montserrat-Bold.ttf"),
]

FONT_CANDIDATES_HINDI = [
    str(_FONTS_DIR / "hindi" / "Baloo2-ExtraBold.ttf"),
    str(_FONTS_DIR / "hindi" / "Khand-Bold.ttf"),
    os.path.expanduser("~/.fonts/hindi/Baloo2-ExtraBold.ttf"),
    os.path.expanduser("~/.fonts/hindi/Khand-Bold.ttf"),
]

def has_devanagari(text: str) -> bool:
    return any("\u0900" <= c <= "\u097f" for c in text)

def get_best_font(size: int, is_bold: bool = True, text: str = "") -> ImageFont.FreeTypeFont:
    if has_devanagari(text):
        for p in FONT_CANDIDATES_HINDI:
            if os.path.exists(p):
                try:
                    return ImageFont.truetype(p, size)
                except Exception:
                    pass
    cands = FONT_CANDIDATES_ANTON if is_bold else FONT_CANDIDATES_POPPINS
    for p in cands:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def create_pill_badge(text: str, height: int, bg_color=(255, 230, 0), text_color=(10, 10, 10)) -> Image.Image:
    """Create a high-impact rounded pill badge like [AUTOMATION] or [FREE]."""
    font_size = int(height * 0.62)
    font = get_best_font(font_size, is_bold=True, text=text)
    
    # Measure text
    dummy = Image.new("RGBA", (1, 1))
    draw_d = ImageDraw.Draw(dummy)
    bbox = draw_d.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    
    pad_x = int(height * 0.55)
    pill_w = tw + (pad_x * 2)
    pill_h = height
    
    # Render at 2x for ultra-crisp antialiasing
    scale = 2
    sw, sh = pill_w * scale, pill_h * scale
    canvas = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    
    radius = sh // 2
    # Pill background
    d.rounded_rectangle((0, 0, sw - 1, sh - 1), radius=radius, fill=bg_color)
    
    # Text centered
    tx = (sw - tw * scale) // 2 - bbox[0] * scale
    ty = (sh - th * scale) // 2 - bbox[1] * scale
    d.text((tx, ty), text, font=get_best_font(font_size * scale, is_bold=True, text=text), fill=text_color)
    
    pill = canvas.resize((pill_w, pill_h), Image.LANCZOS)
    
    # Add tight drop shadow to pill
    pad_shadow = 16
    pill_shadow = Image.new("RGBA", (pill_w + pad_shadow * 2, pill_h + pad_shadow * 2), (0, 0, 0, 0))
    
    # Shadow mask
    s_mask = Image.new("L", (pill_w, pill_h), 0)
    s_draw = ImageDraw.Draw(s_mask)
    s_draw.rounded_rectangle((0, 0, pill_w - 1, pill_h - 1), radius=height // 2, fill=255)
    
    s_blur = Image.new("RGBA", (pill_w + pad_shadow * 2, pill_h + pad_shadow * 2), (0, 0, 0, 180))
    s_blur.putalpha(Image.new("L", (pill_w + pad_shadow * 2, pill_h + pad_shadow * 2), 0))
    s_blur.paste((0, 0, 0, 180), (pad_shadow + 2, pad_shadow + 6), s_mask)
    s_blur = s_blur.filter(ImageFilter.GaussianBlur(6))
    
    pill_shadow.alpha_composite(s_blur)
    pill_shadow.alpha_composite(pill, (pad_shadow, pad_shadow))
    return pill_shadow

def render_volumetric_glow(img: Image.Image, headline: str, badge: str = None, 
                           glow_color=(255, 170, 0), pos="top-left", 
                           custom_scale=1.0) -> Image.Image:
    """Style 1: AI VIDEO + AUTOMATION (Reference Image 1).
    Massive white text with intense golden/amber volumetric rim glow and attached yellow pill badge.
    """
    W, H = img.size
    out = img.convert("RGBA")
    
    # Target headline font size
    base_font_size = int(H * 0.22 * custom_scale)
    font = get_best_font(base_font_size, is_bold=True, text=headline)
    
    # Measure headline
    dummy = Image.new("RGBA", (1, 1))
    d_dummy = ImageDraw.Draw(dummy)
    bbox = d_dummy.textbbox((0, 0), headline, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    
    # Auto-adjust if text exceeds width
    max_allowed_w = int(W * 0.85) if "center" in pos or "top" in pos else int(W * 0.55)
    if tw > max_allowed_w:
        base_font_size = int(base_font_size * (max_allowed_w / tw))
        font = get_best_font(base_font_size, is_bold=True, text=headline)
        bbox = d_dummy.textbbox((0, 0), headline, font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        
    pad = int(base_font_size * 0.8)
    block_w = tw + pad * 2
    block_h = th + pad * 2
    
    # 1. Volumetric Glow Layer
    glow_canvas = Image.new("RGBA", (block_w, block_h), (0, 0, 0, 0))
    d_glow = ImageDraw.Draw(glow_canvas)
    tx = pad - bbox[0]
    ty = pad - bbox[1]
    
    # Draw colored glow mask
    d_glow.text((tx, ty), headline, font=font, fill=(*glow_color, 255))
    
    # Heavy multi-pass Gaussian blur for volumetric backlight radiance
    glow_wide = glow_canvas.filter(ImageFilter.GaussianBlur(int(base_font_size * 0.35)))
    glow_tight = glow_canvas.filter(ImageFilter.GaussianBlur(int(base_font_size * 0.12)))
    
    # Amplify glow intensity
    glow_layer = Image.new("RGBA", (block_w, block_h), (0, 0, 0, 0))
    glow_layer.alpha_composite(glow_wide)
    glow_layer.alpha_composite(glow_wide) # double pass
    glow_layer.alpha_composite(glow_tight)
    
    # 2. Drop Shadow Layer
    shadow_layer = Image.new("RGBA", (block_w, block_h), (0, 0, 0, 0))
    d_shadow = ImageDraw.Draw(shadow_layer)
    d_shadow.text((tx + int(base_font_size * 0.04), ty + int(base_font_size * 0.05)), 
                  headline, font=font, fill=(0, 0, 0, 240))
    shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(int(base_font_size * 0.05)))
    
    # 3. Main Text Layer (Crisp White with subtle inner gradient & sharp outline)
    text_layer = Image.new("RGBA", (block_w, block_h), (0, 0, 0, 0))
    d_text = ImageDraw.Draw(text_layer)
    
    # Thin sharp dark contour stroke
    outline_w = max(2, int(base_font_size * 0.02))
    for ox in range(-outline_w, outline_w + 1):
        for oy in range(-outline_w, outline_w + 1):
            if ox*ox + oy*oy <= outline_w*outline_w:
                d_text.text((tx + ox, ty + oy), headline, font=font, fill=(15, 15, 15, 230))
                
    # Pure white headline
    d_text.text((tx, ty), headline, font=font, fill=(255, 255, 255, 255))
    
    # Composite headline block
    headline_block = Image.new("RGBA", (block_w, block_h), (0, 0, 0, 0))
    headline_block.alpha_composite(glow_layer)
    headline_block.alpha_composite(shadow_layer)
    headline_block.alpha_composite(text_layer)
    
    # Position on canvas
    if pos == "top-left":
        px = int(W * 0.04) - pad
        py = int(H * 0.04) - pad
    elif pos == "top":
        px = (W - block_w) // 2
        py = int(H * 0.04) - pad
    elif pos == "center":
        px = (W - block_w) // 2
        py = (H - block_h) // 2
    else: # default top-left
        px = int(W * 0.04) - pad
        py = int(H * 0.04) - pad
        
    out.alpha_composite(headline_block, (px, py))
    
    # 4. Attached Sub-Badge Pill (e.g. AUTOMATION)
    if badge:
        pill_height = int(base_font_size * 0.50)
        pill = create_pill_badge(badge, pill_height, bg_color=(255, 215, 0), text_color=(10, 10, 10))
        
        # Position badge overlapping bottom-right of headline
        bx = px + pad + tw - int(pill.width * 0.70)
        by = py + pad + th - int(pill_height * 0.35)
        
        # Boundary guard
        bx = max(int(W * 0.04), min(bx, W - pill.width - int(W * 0.04)))
        by = max(int(H * 0.04), min(by, H - pill.height - int(H * 0.15)))
        
        out.alpha_composite(pill, (bx, by))
        
    return out.convert("RGB")

def render_dual_tone_pill(img: Image.Image, headline: str, badge: str = None, 
                          pos="top-left", custom_scale=1.0) -> Image.Image:
    """Style 2: Claude Automation + FREE (Reference Image 2).
    Horizontal clean bold white headline with high-contrast yellow pill badge aligned inline.
    """
    W, H = img.size
    out = img.convert("RGBA")
    
    font_size = int(H * 0.16 * custom_scale)
    font = get_best_font(font_size, is_bold=True, text=headline)
    
    dummy = Image.new("RGBA", (1, 1))
    d_dummy = ImageDraw.Draw(dummy)
    bbox = d_dummy.textbbox((0, 0), headline, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    
    pill_img = None
    total_w = tw
    if badge:
        pill_h = int(font_size * 0.95)
        pill_img = create_pill_badge(badge, pill_h, bg_color=(255, 225, 0), text_color=(10, 10, 10))
        gap = int(font_size * 0.30)
        total_w += gap + pill_img.width
        
    # Scale down if exceeds available space
    max_w = int(W * 0.88)
    if total_w > max_w:
        ratio = max_w / total_w
        font_size = int(font_size * ratio)
        font = get_best_font(font_size, is_bold=True, text=headline)
        bbox = d_dummy.textbbox((0, 0), headline, font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        if badge:
            pill_h = int(font_size * 0.95)
            pill_img = create_pill_badge(badge, pill_h, bg_color=(255, 225, 0), text_color=(10, 10, 10))
            gap = int(font_size * 0.30)
            total_w = tw + gap + pill_img.width
            
    # Position
    if pos == "top":
        start_x = (W - total_w) // 2
        start_y = int(H * 0.05)
    elif pos == "top-left":
        start_x = int(W * 0.05)
        start_y = int(H * 0.05)
    else:
        start_x = int(W * 0.05)
        start_y = int(H * 0.05)
        
    # Soft background scrim underlay for 100% contrast against complex backgrounds
    scrim_h = int(th * 2.2)
    scrim = Image.new("RGBA", (total_w + 60, scrim_h), (0, 0, 0, 0))
    d_scrim = ImageDraw.Draw(scrim)
    d_scrim.rounded_rectangle((0, 0, scrim.width - 1, scrim_h - 1), radius=20, fill=(0, 0, 0, 140))
    scrim = scrim.filter(ImageFilter.GaussianBlur(12))
    out.alpha_composite(scrim, (start_x - 30, start_y - int(th * 0.3)))
    
    # Draw drop shadow for headline
    d_out = ImageDraw.Draw(out)
    shadow_offset = max(3, int(font_size * 0.04))
    d_out.text((start_x + shadow_offset, start_y + shadow_offset - bbox[1]), 
               headline, font=font, fill=(0, 0, 0, 230))
    
    # Draw pure white text
    d_out.text((start_x, start_y - bbox[1]), headline, font=font, fill=(255, 255, 255, 255))
    
    # Place pill badge inline
    if pill_img:
        pill_x = start_x + tw + int(font_size * 0.30)
        pill_y = start_y + (th - pill_img.height) // 2
        out.alpha_composite(pill_img, (pill_x, pill_y))
        
    return out.convert("RGB")

def render_massive_3d_block(img: Image.Image, headline: str, badge: str = None, 
                            color=(255, 230, 0), pos="top", custom_scale=1.0) -> Image.Image:
    """Style 3: AI DRAMAS (Reference Image 3).
    Massive 3D extruded perspective block typography in electric yellow with deep shadow.
    """
    W, H = img.size
    out = img.convert("RGBA")
    
    font_size = int(H * 0.30 * custom_scale)
    font = get_best_font(font_size, is_bold=True, text=headline)
    
    dummy = Image.new("RGBA", (1, 1))
    d_dummy = ImageDraw.Draw(dummy)
    bbox = d_dummy.textbbox((0, 0), headline, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    
    max_w = int(W * 0.90)
    if tw > max_w:
        font_size = int(font_size * (max_w / tw))
        font = get_best_font(font_size, is_bold=True, text=headline)
        bbox = d_dummy.textbbox((0, 0), headline, font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        
    pad = int(font_size * 0.4)
    bw = tw + pad * 2
    bh = th + pad * 2
    
    canvas = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    tx = pad - bbox[0]
    ty = pad - bbox[1]
    
    # Multi-pass 3D extrusion in dark amber/black
    extrude_depth = max(6, int(font_size * 0.08))
    for step in range(extrude_depth, 0, -1):
        ext_color = (15, 10, 0, 240) if step > 2 else (60, 45, 0, 240)
        d.text((tx + step, ty + step), headline, font=font, fill=ext_color)
        
    # Soft ambient drop shadow under the 3D block
    shadow_img = canvas.copy().filter(ImageFilter.GaussianBlur(int(font_size * 0.08)))
    
    # Razor-sharp front text
    d.text((tx, ty), headline, font=font, fill=(*color, 255))
    
    # Position
    if pos == "top":
        px = (W - bw) // 2
        py = int(H * 0.03) - pad
    elif pos == "top-left":
        px = int(W * 0.04) - pad
        py = int(H * 0.03) - pad
    else:
        px = (W - bw) // 2
        py = int(H * 0.03) - pad
        
    # Composite shadow then 3D block
    out.alpha_composite(shadow_img, (px + 6, py + 8))
    out.alpha_composite(canvas, (px, py))
    
    if badge:
        pill_height = int(font_size * 0.40)
        pill = create_pill_badge(badge, pill_height, bg_color=(255, 255, 255), text_color=(10, 10, 10))
        bx = px + pad + tw - int(pill.width * 0.8)
        by = py + pad + th - int(pill_height * 0.2)
        out.alpha_composite(pill, (bx, by))
        
    return out.convert("RGB")

def render_app_squircles(img: Image.Image, left_app="Google Flow", right_app="CapCut", 
                         center_y_ratio=0.75) -> Image.Image:
    """Floating 3D glossy app badges with glowing connecting arrow (Reference Image 1)."""
    W, H = img.size
    out = img.convert("RGBA")
    
    size = int(H * 0.20)
    radius = int(size * 0.28)
    
    # 1. Left Squircle (e.g. Google Flow - Dark Blue Gradient)
    s1 = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d1 = ImageDraw.Draw(s1)
    d1.rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=(12, 18, 28, 245), 
                         outline=(0, 180, 255, 200), width=3)
    # Icon text
    font_app = get_best_font(int(size * 0.24), is_bold=True)
    d1.text((size//2, size//2 - int(size * 0.15)), "Google", font=font_app, fill=(255, 255, 255), anchor="mm")
    d1.text((size//2, size//2 + int(size * 0.15)), "Flow", font=font_app, fill=(0, 210, 255), anchor="mm")
    
    # 2. Right Squircle (e.g. CapCut - White Glossy)
    s2 = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(s2)
    d2.rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=(255, 255, 255, 250), 
                         outline=(220, 220, 220, 200), width=3)
    # Capcut text / logo
    d2.text((size//2, size//2), right_app, font=font_app, fill=(10, 10, 10), anchor="mm")
    
    # Positioning
    cx = W // 2
    cy = int(H * center_y_ratio)
    gap = int(size * 0.70)
    
    x1 = cx - size - gap // 2
    x2 = cx + gap // 2
    y_pos = cy - size // 2
    
    # Draw glowing connecting arrow between them
    arrow_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d_arrow = ImageDraw.Draw(arrow_layer)
    ax1 = x1 + size + 10
    ax2 = x2 - 10
    ay = cy
    
    # Yellow curved arrow
    d_arrow.line([(ax1, ay), (ax2 - 15, ay)], fill=(255, 215, 0, 255), width=8)
    d_arrow.polygon([(ax2, ay), (ax2 - 20, ay - 12), (ax2 - 20, ay + 12)], fill=(255, 215, 0, 255))
    
    # Arrow glow
    arrow_glow = arrow_layer.filter(ImageFilter.GaussianBlur(8))
    
    out.alpha_composite(arrow_glow)
    out.alpha_composite(arrow_layer)
    
    # Paste squircles with drop shadows
    s_shadow = Image.new("RGBA", (size + 20, size + 20), (0, 0, 0, 0))
    s_mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(s_mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=255)
    s_shadow.paste((0, 0, 0, 180), (10, 14), s_mask)
    s_shadow = s_shadow.filter(ImageFilter.GaussianBlur(8))
    
    out.alpha_composite(s_shadow, (x1 - 10, y_pos - 10))
    out.alpha_composite(s1, (x1, y_pos))
    
    out.alpha_composite(s_shadow, (x2 - 10, y_pos - 10))
    out.alpha_composite(s2, (x2, y_pos))
    
    return out.convert("RGB")

def apply_viral_textcraft(image_path: str, headline: str, badge: str = None, 
                         style: str = "volumetric_glow", pos: str = "top-left", 
                         add_apps: bool = False, left_app: str = "Google Flow", 
                         right_app: str = "CapCut", output_path: str = None) -> str:
    """Main entrypoint for viral textcraft processing."""
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Base image not found: {image_path}")
        
    img = Image.open(image_path).convert("RGB")
    
    if style == "volumetric_glow":
        res = render_volumetric_glow(img, headline, badge=badge, pos=pos)
    elif style == "dual_tone_pill":
        res = render_dual_tone_pill(img, headline, badge=badge, pos=pos)
    elif style == "massive_3d_block":
        res = render_massive_3d_block(img, headline, badge=badge, pos=pos)
    else:
        res = render_volumetric_glow(img, headline, badge=badge, pos=pos)
        
    if add_apps:
        res = render_app_squircles(res, left_app=left_app, right_app=right_app)
        
    if not output_path:
        p = Path(image_path)
        output_path = str(p.with_name(f"{p.stem}_textcraft{p.suffix}"))
        
    res.save(output_path, quality=95)
    return output_path

def main():
    parser = argparse.ArgumentParser(description="Master Viral Thumbnail TextCraft Engine")
    parser.add_argument("--base", required=True, help="Input base thumbnail image")
    parser.add_argument("--headline", required=True, help="Main headline text (e.g. 'AI VIDEO')")
    parser.add_argument("--badge", default=None, help="Pill badge text (e.g. 'AUTOMATION' or 'FREE')")
    parser.add_argument("--style", default="volumetric_glow", 
                        choices=["volumetric_glow", "dual_tone_pill", "massive_3d_block"],
                        help="Typography archetype")
    parser.add_argument("--pos", default="top-left", choices=["top-left", "top", "center"], 
                        help="Typography position")
    parser.add_argument("--apps", action="store_true", help="Add floating 3D app squircles with arrow")
    parser.add_argument("--left_app", default="Google Flow", help="Left squircle name")
    parser.add_argument("--right_app", default="CapCut", help="Right squircle name")
    parser.add_argument("-o", "--output", default=None, help="Output image file path")
    
    args = parser.parse_args()
    out = apply_viral_textcraft(
        args.base, args.headline, badge=args.badge, style=args.style,
        pos=args.pos, add_apps=args.apps, left_app=args.left_app,
        right_app=args.right_app, output_path=args.output
    )
    print(f"✅ TextCraft Master Success: Rendered '{args.headline}' [{args.badge or ''}] -> {out}")

if __name__ == "__main__":
    main()
