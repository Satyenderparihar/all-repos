#!/usr/bin/env python3
"""
scripts/generate_split_tests.py — YouTube Studio 3-Way A/B/C Test Packager
Part of Satyanarayan Studio: ab-split-test-factory

Generates 3 psychologically distinct thumbnail variants (Emotion Focus, Prop Focus, Bold Box Minimalist)
and 3 hook variations tailored for YouTube Studio's 'Test & Compare' split-testing engine.
"""

import os
import sys
import json
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

FONT_SEARCH_PATHS = [
    "/data/user/0/com.termux/files/home/.fonts/english/LiberationSans-Bold.ttf",
    "/data/user/0/com.termux/files/home/.fonts/english/Anton-Regular.ttf",
    "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-Bold.ttf",
    "/system/fonts/Roboto-Regular.ttf"
]

def is_devanagari(text):
    return any('\u0900' <= ch <= '\u097f' for ch in str(text or ""))

def get_font(size=48, bold=True, text=""):
    search = []
    if text and is_devanagari(text):
        search.extend([
            "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-ExtraBold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-Bold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/Khand-Bold.ttf",
            "/data/user/0/com.termux/files/home/.gemini/config/skills/viral-thumbnail-master/scripts/fonts/mukta_Mukta-ExtraBold.ttf"
        ])
    search.extend(FONT_SEARCH_PATHS)
    for path in search:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()

def create_variant_a_emotion(base_img_path, output_path, headline="EXPOSED"):
    """Variant A: Emotion / Face Focus with Cyan Rim Lighting."""
    img = Image.open(base_img_path).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    draw = ImageDraw.Draw(img)
    
    # Bottom-left dark gradient for text readability
    grad = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(grad)
    for y in range(600, 1080):
        alpha = int(((y - 600) / 480.0) * 190)
        gdraw.line([(0, y), (1920, y)], fill=(0, 0, 0, alpha))
    img = Image.alpha_composite(img.convert("RGBA"), grad).convert("RGB")
    draw = ImageDraw.Draw(img)
    
    # Bold Pill Tag
    font = get_font(size=72, bold=True)
    draw.rounded_rectangle([80, 880, 80 + len(headline) * 44 + 60, 990], radius=16, fill=(255, 0, 50))
    draw.text((110, 895), headline.upper(), fill=(255, 255, 255), font=font)
    
    img.save(output_path, quality=95)
    return output_path

def create_variant_b_prop(base_img_path, output_path, label="THE TRAP"):
    """Variant B: High-Stakes Prop Focus with Mystery Callout."""
    img = Image.open(base_img_path).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    draw = ImageDraw.Draw(img)
    
    # Dark vignette edges
    vignette = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    vdraw = ImageDraw.Draw(vignette)
    vdraw.rectangle([0, 0, 1920, 1080], outline=(0, 0, 0, 180), width=120)
    img = Image.alpha_composite(img.convert("RGBA"), vignette.filter(ImageFilter.GaussianBlur(radius=50))).convert("RGB")
    draw = ImageDraw.Draw(img)
    
    # Forensic Warning Stamp Badge
    font = get_font(size=64, bold=True)
    bx, by = 1350, 160
    draw.rounded_rectangle([bx, by, bx + 440, by + 110], radius=12, fill=(255, 220, 0), outline=(0, 0, 0), width=6)
    draw.text((bx + 35, by + 22), label.upper(), fill=(0, 0, 0), font=font)
    
    img.save(output_path, quality=95)
    return output_path

def create_variant_c_box_minimalist(base_img_path, output_path, line1="₹500 का", line2="असली सच"):
    """Variant C: Modern High-CTR Highlight Box Typography."""
    img = Image.open(base_img_path).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    draw = ImageDraw.Draw(img)
    
    font = get_font(size=88, bold=True)
    
    # Box 1: Yellow on Black
    draw.rectangle([80, 140, 80 + len(line1) * 55 + 50, 265], fill=(255, 220, 0))
    draw.text((105, 145), line1, fill=(0, 0, 0), font=font)
    
    # Box 2: White on Crimson
    draw.rectangle([80, 290, 80 + len(line2) * 55 + 50, 415], fill=(225, 20, 30))
    draw.text((105, 295), line2, fill=(255, 255, 255), font=font)
    
    img.save(output_path, quality=95)
    return output_path

def generate_ab_split_package(base_image, topic, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    
    var_a_path = os.path.join(output_dir, "Thumbnail_Variant_A_Emotion.jpg")
    var_b_path = os.path.join(output_dir, "Thumbnail_Variant_B_Prop.jpg")
    var_c_path = os.path.join(output_dir, "Thumbnail_Variant_C_BoxMinimalist.jpg")
    
    create_variant_a_emotion(base_image, var_a_path, headline="EXPOSED")
    create_variant_b_prop(base_image, var_b_path, label="THE TRAP")
    create_variant_c_box_minimalist(base_image, var_c_path, line1=f"{topic[:6]}", line2="का सच")
    
    # 3 Hook Variations for Video Edit
    manifest = {
        "topic": topic,
        "youtube_studio_feature": "Test & Compare (3-Way Split Test)",
        "thumbnails": {
            "variant_A": {
                "file": var_a_path,
                "strategy": "Emotion & Face Focus",
                "hypothesis": "High facial expression drives highest mobile CTR among casual browsers."
            },
            "variant_B": {
                "file": var_b_path,
                "strategy": "High-Stakes Prop & Warning Callout",
                "hypothesis": "Mystery prop creates strong curiosity gap in suggested video recommendations."
            },
            "variant_C": {
                "file": var_c_path,
                "strategy": "High-Contrast Highlight Box Typography",
                "hypothesis": "Ultra-bold 3-word headline captures 0.1s glance in YouTube dark mode feed."
            }
        },
        "hook_variations": [
            {"variant": "A_Curiosity", "text": f"{topic} के बारे में वो सच जो 99% लोग कभी नहीं मानेंगे।"},
            {"variant": "B_Exposé", "text": f"यह कोई इत्तेफाक नहीं था, बल्कि {topic} का सबसे बड़ा खेल था।"},
            {"variant": "C_30s_Hack", "text": f"अगली बार जब {topic} का सामना हो, तो बस यह 30 सेकंड का नियम याद रखना।"}
        ]
    }
    
    manifest_path = os.path.join(output_dir, "ab_test_manifest.json")
    with open(manifest_path, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
        
    print("\n" + "=" * 68)
    print("  🧪 A/B SPLIT TEST FACTORY // YOUTUBE 'TEST & COMPARE' PACKAGE READY")
    print("=" * 68)
    print(f"  • Variant A (Emotion):        {var_a_path}")
    print(f"  • Variant B (Prop Focus):     {var_b_path}")
    print(f"  • Variant C (Box Minimalist): {var_c_path}")
    print(f"  • Test Manifest JSON:         {manifest_path}")
    print("=" * 68 + "\n")
    return manifest

def main():
    parser = argparse.ArgumentParser(description="YouTube Studio 3-Way A/B Test Packager")
    parser.add_argument("--image", "-i", required=True, help="Base master image or thumbnail")
    parser.add_argument("--topic", "-t", required=True, help="Video topic")
    parser.add_argument("--output_dir", "-o", required=True, help="Output directory for test package")
    args = parser.parse_args()
    
    generate_ab_split_package(args.image, args.topic, args.output_dir)

if __name__ == "__main__":
    main()
