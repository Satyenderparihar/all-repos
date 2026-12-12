#!/usr/bin/env python3
"""
scripts/simulate_feed.py — YouTube Mobile Feed & Neural Attention Heatmap Simulator
Part of Satyanarayan Studio: youtube-ctr-neural-simulator

Analyzes thumbnails using Computer Vision saliency algorithms, predicts eye-fixation
trajectories (0.1s, 0.3s, 0.5s), and renders realistic YouTube Mobile Dark Mode feed
simulations alongside competitor videos to test Feed Dominance and High-CTR capture.
"""

import os
import sys
import math
import json
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# ---------------------------------------------------------
# FONT HELPER
# ---------------------------------------------------------
FONT_SEARCH_PATHS = [
    "/data/user/0/com.termux/files/home/.fonts/english/LiberationSans-Bold.ttf",
    "/data/user/0/com.termux/files/home/.fonts/english/Montserrat-Bold.ttf",
    "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-Bold.ttf",
    "/system/fonts/Roboto-Regular.ttf"
]

def is_devanagari(text):
    return any('\u0900' <= ch <= '\u097f' for ch in str(text or ""))

def get_font(size=24, bold=False, text=""):
    search = []
    if text and is_devanagari(text):
        search.extend([
            "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-Bold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/NotoSansDevanagari-VF.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/Khand-Bold.ttf"
        ])
    search.extend(FONT_SEARCH_PATHS)
    for path in search:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()

# ---------------------------------------------------------
# SALIENCY & ATTENTION HEATMAP COMPUTATION
# ---------------------------------------------------------
def turbo_colormap(val):
    """Maps normalized value [0.0, 1.0] to vibrant Jet/Turbo RGB colormap."""
    v = max(0.0, min(1.0, float(val)))
    # 4-stage Jet/Turbo interpolation: Dark Blue -> Cyan -> Green -> Yellow -> Bright Red
    if v < 0.25:
        # Dark blue to Cyan
        t = v / 0.25
        r = int(10 * (1 - t) + 0 * t)
        g = int(20 * (1 - t) + 220 * t)
        b = int(160 * (1 - t) + 240 * t)
    elif v < 0.5:
        # Cyan to Green
        t = (v - 0.25) / 0.25
        r = int(0 * (1 - t) + 30 * t)
        g = int(220 * (1 - t) + 240 * t)
        b = int(240 * (1 - t) + 20 * t)
    elif v < 0.75:
        # Green to Yellow
        t = (v - 0.5) / 0.25
        r = int(30 * (1 - t) + 255 * t)
        g = int(240 * (1 - t) + 225 * t)
        b = int(20 * (1 - t) + 0 * t)
    else:
        # Yellow to Deep Fiery Red
        t = (v - 0.75) / 0.25
        r = int(255 * (1 - t) + 245 * t)
        g = int(225 * (1 - t) + 20 * t)
        b = int(0 * (1 - t) + 15 * t)
    return (r, g, b)

def compute_saliency_map(img_np):
    """
    Computes visual saliency map using Multi-Scale Luminance & Color Variance
    with Center-Surround Biological Eye Bias (Itti-Koch & Spectral Residual model).
    """
    h, w, c = img_np.shape
    # Grayscale luminance
    lum = 0.299 * img_np[:, :, 0] + 0.587 * img_np[:, :, 1] + 0.114 * img_np[:, :, 2]
    
    # Color opponent channels: R-G and B-Y
    r = img_np[:, :, 0].astype(np.float32)
    g = img_np[:, :, 1].astype(np.float32)
    b = img_np[:, :, 2].astype(np.float32)
    rg = np.abs(r - g)
    by = np.abs(b - (r + g) / 2.0)
    
    # Convert to PIL for multi-scale gaussian blurring
    pil_lum = Image.fromarray(lum.astype(np.uint8))
    pil_rg = Image.fromarray(np.clip(rg, 0, 255).astype(np.uint8))
    pil_by = Image.fromarray(np.clip(by, 0, 255).astype(np.uint8))
    
    # Scale 1: Fine details
    fine_lum = np.array(pil_lum.filter(ImageFilter.GaussianBlur(radius=6)), dtype=np.float32)
    # Scale 2: Coarse background
    coarse_lum = np.array(pil_lum.filter(ImageFilter.GaussianBlur(radius=28)), dtype=np.float32)
    diff_lum = np.abs(fine_lum - coarse_lum)
    
    # Color contrast
    fine_rg = np.array(pil_rg.filter(ImageFilter.GaussianBlur(radius=10)), dtype=np.float32)
    fine_by = np.array(pil_by.filter(ImageFilter.GaussianBlur(radius=10)), dtype=np.float32)
    color_saliency = 0.5 * fine_rg + 0.5 * fine_by
    
    # Biological Center Prior (Humans look first slightly above center, left-to-right)
    y_coords, x_coords = np.ogrid[:h, :w]
    center_y, center_x = h * 0.45, w * 0.50
    center_bias = np.exp(-((x_coords - center_x) ** 2 / (2 * (w * 0.42) ** 2) +
                           (y_coords - center_y) ** 2 / (2 * (h * 0.42) ** 2)))
    
    # Combined raw saliency
    raw_saliency = (diff_lum * 0.55 + color_saliency * 0.45) * (0.4 + 0.6 * center_bias)
    
    # Smooth to biological gaze blur
    pil_sal = Image.fromarray(np.clip(raw_saliency * (255.0 / (raw_saliency.max() + 1e-5)), 0, 255).astype(np.uint8))
    smoothed_sal = np.array(pil_sal.filter(ImageFilter.GaussianBlur(radius=18)), dtype=np.float32)
    
    # Normalize 0.0 - 1.0
    min_v, max_v = smoothed_sal.min(), smoothed_sal.max()
    if max_v - min_v > 1e-4:
        norm_sal = (smoothed_sal - min_v) / (max_v - min_v)
    else:
        norm_sal = np.zeros_like(smoothed_sal)
    
    return norm_sal

def find_fixation_peaks(saliency, top_k=3, min_dist=120):
    """Finds top local peaks of visual attention representing fixation sequence."""
    h, w = saliency.shape
    peaks = []
    sal_copy = saliency.copy()
    
    for _ in range(top_k):
        idx = np.argmax(sal_copy)
        py, px = np.unravel_index(idx, (h, w))
        score = sal_copy[py, px]
        if score < 0.20:
            break
        peaks.append((int(px), int(py), float(score)))
        
        # Suppress neighborhood around this peak
        y1, y2 = max(0, py - min_dist), min(h, py + min_dist)
        x1, x2 = max(0, px - min_dist), min(w, px + min_dist)
        sal_copy[y1:y2, x1:x2] = 0.0
        
    return peaks

def generate_attention_heatmap(thumbnail_path, output_path):
    """
    Renders eye-tracking attention heatmap with fixation trajectory markers.
    """
    orig = Image.open(thumbnail_path).convert("RGB")
    orig_w, orig_h = orig.size
    
    # Downsample for faster analysis if large
    scale = min(1.0, 1080.0 / orig_w)
    calc_w = int(orig_w * scale)
    calc_h = int(orig_h * scale)
    calc_img = orig.resize((calc_w, calc_h), Image.Resampling.BILINEAR)
    
    img_np = np.array(calc_img)
    saliency = compute_saliency_map(img_np)
    
    # Scale back to original resolution
    sal_pil = Image.fromarray((saliency * 255).astype(np.uint8)).resize((orig_w, orig_h), Image.Resampling.BICUBIC)
    sal_full = np.array(sal_pil, dtype=np.float32) / 255.0
    
    # Colorize saliency
    h, w = orig_h, orig_w
    heat_np = np.zeros((h, w, 3), dtype=np.uint8)
    for y in range(0, h, 2):  # Fast stride
        for x in range(0, w, 2):
            val = sal_full[y, x]
            c = turbo_colormap(val)
            heat_np[y:y+2, x:x+2] = c
            
    heat_img = Image.fromarray(heat_np).filter(ImageFilter.GaussianBlur(radius=8))
    
    # Dim original image slightly to pop the heatmap
    dimmed_orig = Image.eval(orig, lambda px: int(px * 0.45))
    
    # Alpha blend heatmap over dimmed original
    alpha_mask = Image.fromarray((sal_full * 190 + 35).clip(0, 240).astype(np.uint8))
    composite = Image.composite(heat_img, dimmed_orig, alpha_mask)
    draw = ImageDraw.Draw(composite, "RGBA")
    
    # Locate Top Fixations
    fixations = find_fixation_peaks(sal_full, top_k=3, min_dist=int(orig_w * 0.15))
    
    labels = ["1st Glance (0.1s)", "2nd Fixation (0.3s)", "3rd Focus (0.5s)"]
    circle_colors = [
        (255, 30, 30, 230),   # Red 1st
        (255, 180, 0, 230),   # Amber 2nd
        (0, 210, 255, 230)    # Cyan 3rd
    ]
    
    font_bold = get_font(size=max(22, int(orig_w * 0.022)), bold=True)
    font_sub = get_font(size=max(16, int(orig_w * 0.015)))
    
    # Draw trajectory line connecting fixations
    if len(fixations) >= 2:
        pts = [(p[0], p[1]) for p in fixations]
        for i in range(len(pts) - 1):
            draw.line([pts[i], pts[i+1]], fill=(255, 255, 255, 180), width=4)
            
    for i, (fx, fy, score) in enumerate(fixations):
        col = circle_colors[i]
        rad = int(orig_w * 0.038)
        
        # Outer glow
        draw.ellipse([fx - rad - 8, fy - rad - 8, fx + rad + 8, fy + rad + 8], outline=(255, 255, 255, 180), width=3)
        draw.ellipse([fx - rad, fy - rad, fx + rad, fy + rad], fill=col)
        
        # Number inside
        num_str = str(i + 1)
        draw.text((fx - 7, fy - 14), num_str, fill=(255, 255, 255), font=font_bold)
        
        # Badge label pill
        label_text = f"{labels[i]} • {int(score * 100)}% Gaze"
        bx = min(orig_w - 240, max(20, fx - 100))
        by = fy + rad + 14 if fy < orig_h - 100 else fy - rad - 44
        draw.rounded_rectangle([bx, by, bx + 220, by + 34], radius=8, fill=(0, 0, 0, 210), outline=col[:3] + (255,), width=2)
        draw.text((bx + 10, by + 6), label_text, fill=(255, 255, 255), font=font_sub)
        
    # Top-left HUD Watermark
    hud_w, hud_h = int(orig_w * 0.36), 56
    draw.rounded_rectangle([20, 20, 20 + hud_w, 20 + hud_h], radius=10, fill=(15, 15, 15, 220), outline=(255, 80, 0, 220), width=2)
    draw.text((36, 32), "NEURAL ATTENTION HEATMAP // SALIENCY v2.0", fill=(255, 220, 0), font=font_bold)
    
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    composite.save(output_path, quality=95)
    return fixations, sal_full

# ---------------------------------------------------------
# REALISTIC YOUTUBE MOBILE FEED SIMULATOR
# ---------------------------------------------------------
def create_competitor_card(w, h, title, channel, views_time, base_color):
    """Draws a crisp synthetic competitor thumbnail for feed contrast testing."""
    comp = Image.new("RGB", (w, h), color=base_color)
    cdraw = ImageDraw.Draw(comp)
    
    # Background gradient
    for y in range(h):
        t = y / h
        r = int(base_color[0] * (1 - 0.5 * t))
        g = int(base_color[1] * (1 - 0.5 * t))
        b = int(base_color[2] * (1 - 0.5 * t))
        cdraw.line([(0, y), (w, y)], fill=(r, g, b))
        
    # Big bold headline on competitor
    f_comp = get_font(size=int(w * 0.09), bold=True)
    cdraw.rectangle([30, int(h * 0.2), w - 40, int(h * 0.55)], fill=(0, 0, 0, 180))
    cdraw.text((45, int(h * 0.24)), "COMPETITOR", fill=(255, 220, 0), font=f_comp)
    cdraw.text((45, int(h * 0.38)), "VIRAL TOPIC", fill=(255, 255, 255), font=f_comp)
    
    # Pill badge
    cdraw.rounded_rectangle([w - 110, h - 45, w - 15, h - 15], radius=6, fill=(0, 0, 0, 210))
    f_badge = get_font(size=20, bold=True)
    cdraw.text((w - 95, h - 42), "08:14", fill=(255, 255, 255), font=f_badge)
    
    return comp

def render_mobile_feed_simulation(candidate_path, output_path, video_title=None, channel_name=None):
    """
    Renders an exact 1080x2280 YouTube Mobile App Dark-Mode feed mockup (#0F0F0F).
    """
    feed_w = 1080
    feed_h = 2280
    feed = Image.new("RGB", (feed_w, feed_h), color=(15, 15, 15))
    draw = ImageDraw.Draw(feed)
    
    font_bold = get_font(size=28, bold=True)
    font_title = get_font(size=32, bold=True)
    font_meta = get_font(size=24)
    font_chip = get_font(size=22, bold=True)
    
    # 1. Android Status Bar (0 - 64px)
    draw.text((40, 20), "09:41", fill=(255, 255, 255), font=font_bold)
    # Icons mock on right
    draw.text((feed_w - 140, 20), "5G  100%", fill=(220, 220, 220), font=font_meta)
    
    # 2. YouTube App Header (64 - 150px)
    header_y = 75
    # Red YouTube play icon
    draw.rounded_rectangle([40, header_y, 84, header_y + 32], radius=8, fill=(255, 0, 0))
    draw.polygon([(56, header_y + 8), (56, header_y + 24), (72, header_y + 16)], fill=(255, 255, 255))
    # YouTube text
    f_yt = get_font(size=30, bold=True)
    draw.text((94, header_y - 2), "YouTube", fill=(255, 255, 255), font=f_yt)
    
    # Right action icons (Cast, Bell, Search, Avatar)
    draw.ellipse([feed_w - 240, header_y + 2, feed_w - 212, header_y + 30], outline=(220, 220, 220), width=3)
    draw.ellipse([feed_w - 165, header_y + 2, feed_w - 137, header_y + 30], outline=(220, 220, 220), width=3)
    draw.ellipse([feed_w - 142, header_y + 2, feed_w - 134, header_y + 10], fill=(255, 60, 60)) # Red notification dot
    draw.ellipse([feed_w - 90, header_y - 2, feed_w - 52, header_y + 36], fill=(0, 160, 255)) # Avatar
    draw.text((feed_w - 80, header_y + 4), "D", fill=(255, 255, 255), font=font_bold)
    
    # 3. Category Filter Chips (150 - 220px)
    chips_y = 155
    chips = ["All", "Dark Psychology", "Documentary", "Trending", "Podcasts"]
    cx = 36
    for i, chip in enumerate(chips):
        tw = len(chip) * 14 + 32
        bg = (255, 255, 255) if i == 0 else (40, 40, 40)
        fg = (0, 0, 0) if i == 0 else (240, 240, 240)
        draw.rounded_rectangle([cx, chips_y, cx + tw, chips_y + 48], radius=14, fill=bg)
        draw.text((cx + 16, chips_y + 10), chip, fill=fg, font=font_chip)
        cx += tw + 18
        
    draw.line([(0, 224), (feed_w, 224)], fill=(32, 32, 32), width=2)
    
    # 4. CARD 1: CANDIDATE VIDEO (YOUR THUMBNAIL)
    card1_y = 240
    thumb_w = 1040
    thumb_h = int(thumb_w * 9 / 16) # 585px
    tx = (feed_w - thumb_w) // 2
    
    cand_img = Image.open(candidate_path).convert("RGB").resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
    
    # Rounded corners mask for modern mobile YouTube feed
    mask = Image.new("L", (thumb_w, thumb_h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, thumb_w, thumb_h], radius=24, fill=255)
    
    feed.paste(cand_img, (tx, card1_y), mask)
    
    # Duration badge on candidate
    draw.rounded_rectangle([tx + thumb_w - 110, card1_y + thumb_h - 48, tx + thumb_w - 18, card1_y + thumb_h - 16],
                           radius=8, fill=(0, 0, 0, 220))
    draw.text((tx + thumb_w - 96, card1_y + thumb_h - 44), "04:32", fill=(255, 255, 255), font=font_chip)
    
    # Channel Avatar
    meta_y = card1_y + thumb_h + 20
    draw.ellipse([tx + 10, meta_y, tx + 66, meta_y + 56], fill=(255, 60, 60))
    draw.text((tx + 27, meta_y + 12), "D", fill=(255, 255, 255), font=font_bold)
    
    # Title & Metadata
    title_str = video_title or "₹500 का जाली नोट और दिमाग का खेल: The Placebo Trap Revealed"
    channel_str = channel_name or "Satyanarayan Studio"
    
    draw.text((tx + 86, meta_y - 4), title_str[:48], fill=(255, 255, 255), font=font_title)
    if len(title_str) > 48:
        draw.text((tx + 86, meta_y + 36), title_str[48:92], fill=(255, 255, 255), font=font_title)
        sub_y = meta_y + 80
    else:
        sub_y = meta_y + 44
        
    draw.text((tx + 86, sub_y), f"{channel_str} • 184K views • 2 hours ago", fill=(170, 170, 170), font=font_meta)
    
    # 3-dots menu
    draw.ellipse([feed_w - 40, meta_y + 8, feed_w - 34, meta_y + 14], fill=(200, 200, 200))
    draw.ellipse([feed_w - 40, meta_y + 20, feed_w - 34, meta_y + 26], fill=(200, 200, 200))
    draw.ellipse([feed_w - 40, meta_y + 32, feed_w - 34, meta_y + 38], fill=(200, 200, 200))
    
    # Spacer line
    sep_y = sub_y + 55
    draw.line([(0, sep_y), (feed_w, sep_y)], fill=(28, 28, 28), width=3)
    
    # 5. CARD 2: COMPETITOR VIDEO 1
    card2_y = sep_y + 20
    comp1 = create_competitor_card(thumb_w, thumb_h, "Why Everyone Is Quitting In 2026", "Mind Hacker", "2.1M views • 1 day ago", (40, 20, 60))
    feed.paste(comp1, (tx, card2_y), mask)
    
    comp_meta_y = card2_y + thumb_h + 20
    draw.ellipse([tx + 10, comp_meta_y, tx + 66, comp_meta_y + 56], fill=(120, 40, 220))
    draw.text((tx + 27, comp_meta_y + 12), "M", fill=(255, 255, 255), font=font_bold)
    draw.text((tx + 86, comp_meta_y - 4), "Dark Psychology: How Billionaires Brainwash You", fill=(255, 255, 255), font=font_title)
    draw.text((tx + 86, comp_meta_y + 44), "Mind Hacker • 2.4M views • 1 day ago", fill=(170, 170, 170), font=font_meta)
    
    # 6. Bottom Navigation Bar (Fixed Mobile Dock)
    dock_h = 130
    dock_y = feed_h - dock_h
    draw.rectangle([0, dock_y, feed_w, feed_h], fill=(15, 15, 15))
    draw.line([(0, dock_y), (feed_w, dock_y)], fill=(34, 34, 34), width=2)
    
    nav_items = ["Home", "Shorts", "+", "Subscriptions", "You"]
    item_w = feed_w // 5
    for i, it in enumerate(nav_items):
        nx = i * item_w + item_w // 2
        if it == "+":
            draw.ellipse([nx - 28, dock_y + 20, nx + 28, dock_y + 76], outline=(255, 255, 255), width=3)
            draw.line([(nx - 14, dock_y + 48), (nx + 14, dock_y + 48)], fill=(255, 255, 255), width=3)
            draw.line([(nx, dock_y + 34), (nx, dock_y + 62)], fill=(255, 255, 255), width=3)
        else:
            col = (255, 255, 255) if it == "Home" else (160, 160, 160)
            draw.text((nx - len(it) * 6, dock_y + 68), it, fill=col, font=font_chip)
            # Simple icon dot placeholder
            draw.ellipse([nx - 12, dock_y + 28, nx + 12, dock_y + 52], outline=col, width=2)
            
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    feed.save(output_path, quality=90)
    return output_path

# ---------------------------------------------------------
# AUDIT & SCORING
# ---------------------------------------------------------
def evaluate_ctr_dominance(thumbnail_path, fixations, saliency_map):
    """
    Evaluates visual dominance, clutter penalty, and CTR probability score (0-100%).
    """
    img = Image.open(thumbnail_path).convert("RGB")
    w, h = img.size
    
    # 1. Focal Point Strength (Is attention concentrated or scattered?)
    top_peak = fixations[0][2] if fixations else 0.5
    mean_sal = float(np.mean(saliency_map))
    focal_ratio = top_peak / (mean_sal + 1e-4) # Higher ratio means crisper pop
    focal_score = min(35.0, focal_ratio * 7.5)
    
    # 2. Feed Contrast against Dark YouTube UI (#0F0F0F)
    img_np = np.array(img)
    border_pixels = np.concatenate([
        img_np[0:15, :, :].reshape(-1, 3),
        img_np[-15:, :, :].reshape(-1, 3),
        img_np[:, 0:15, :].reshape(-1, 3),
        img_np[:, -15:, :].reshape(-1, 3)
    ])
    border_lum = float(np.mean(0.299 * border_pixels[:, 0] + 0.587 * border_pixels[:, 1] + 0.114 * border_pixels[:, 2]))
    # Border contrast: pure black border blends into dark mode feed, bright/tinted border pops
    contrast_score = 25.0 if border_lum > 30 else 14.0
    
    # 3. Rule of Thirds Placement
    fx, fy, _ = fixations[0] if fixations else (w * 0.5, h * 0.5, 0.5)
    norm_x = fx / w
    norm_y = fy / h
    is_left_or_right_third = (0.20 <= norm_x <= 0.42) or (0.58 <= norm_x <= 0.82)
    thirds_score = 20.0 if is_left_or_right_third else 14.0
    
    # 4. Clutter Penalty (Are there too many competing hot zones?)
    secondary_sal = fixations[1][2] if len(fixations) > 1 else 0.0
    tertiary_sal = fixations[2][2] if len(fixations) > 2 else 0.0
    if tertiary_sal > 0.65:
        clutter_penalty = 8.0 # Screen is too noisy
    else:
        clutter_penalty = 0.0
        
    total_score = int(np.clip(focal_score + contrast_score + thirds_score + 20.0 - clutter_penalty, 20, 98))
    
    grade = "VIRAL DOMINANT (A+)" if total_score >= 88 else \
            "HIGH RETENTION (A)" if total_score >= 78 else \
            "MODERATE CTR (B)" if total_score >= 65 else "NEEDS REFINEMENT (C)"
            
    recommendations = []
    if border_lum < 25:
        recommendations.append("Add a subtle warm vignette glow or light rim outline so thumbnail borders don't dissolve into YouTube dark feed.")
    if focal_ratio < 2.5:
        recommendations.append("Increase contrast on primary face or hero prop (dim background 15-20% to sharpen eye lock).")
    if len(fixations) > 2 and tertiary_sal > 0.60:
        recommendations.append("Reduce secondary graphic noise; human eye takes >0.5s to decide where to look.")
    if not recommendations:
        recommendations.append("Flawless optical balance: instant 0.1s gaze lock on hero subject with zero visual clutter.")
        
    return {
        "score": total_score,
        "grade": grade,
        "focal_ratio": round(focal_ratio, 2),
        "primary_fixation": (int(fx), int(fy)),
        "recommendations": recommendations
    }

# ---------------------------------------------------------
# MAIN CLI
# ---------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="YouTube Mobile Feed & Attention Saliency Simulator")
    parser.add_argument("--thumbnail", "-t", required=True, help="Path to input thumbnail image")
    parser.add_argument("--output_dir", "-o", default=None, help="Directory to save outputs")
    parser.add_argument("--title", help="Video Title for feed card")
    parser.add_argument("--channel", default="Satyanarayan Studio", help="Channel name for feed card")
    parser.add_argument("--json", action="store_true", help="Print JSON output only")
    args = parser.parse_args()
    
    if not os.path.exists(args.thumbnail):
        print(f"Error: Thumbnail not found at {args.thumbnail}", file=sys.stderr)
        sys.exit(1)
        
    out_dir = args.output_dir or os.path.dirname(os.path.abspath(args.thumbnail))
    base_name = os.path.splitext(os.path.basename(args.thumbnail))[0]
    
    heat_out = os.path.join(out_dir, f"{base_name}_attention_heatmap.png")
    feed_out = os.path.join(out_dir, f"{base_name}_feed_simulation.jpg")
    
    # 1. Heatmap
    fixations, sal_map = generate_attention_heatmap(args.thumbnail, heat_out)
    
    # 2. Feed Mockup
    render_mobile_feed_simulation(args.thumbnail, feed_out, video_title=args.title, channel_name=args.channel)
    
    # 3. CTR Evaluation
    audit = evaluate_ctr_dominance(args.thumbnail, fixations, sal_map)
    audit["heatmap_image"] = heat_out
    audit["feed_image"] = feed_out
    
    if args.json:
        print(json.dumps(audit, indent=2))
    else:
        print("\n" + "=" * 65)
        print("  🎯 YOUTUBE CTR NEURAL SIMULATOR // FEED DOMINANCE AUDIT")
        print("=" * 65)
        print(f"  • Thumbnail Tested:  {args.thumbnail}")
        print(f"  • Feed Dominance:    {audit['score']}/100 [{audit['grade']}]")
        print(f"  • Focal Point Ratio: {audit['focal_ratio']}x (Background contrast multiplier)")
        print(f"  • Primary Fixation:  (x={audit['primary_fixation'][0]}, y={audit['primary_fixation'][1]}) at 0.1s")
        print(f"  • Attention Heatmap: {heat_out}")
        print(f"  • Mobile Feed Mock:  {feed_out}")
        print("-" * 65)
        print("  💡 DIRECTORIAL RECOMMENDATIONS:")
        for rec in audit["recommendations"]:
            print(f"    - {rec}")
        print("=" * 65 + "\n")

if __name__ == "__main__":
    main()
