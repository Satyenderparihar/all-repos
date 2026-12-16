#!/usr/bin/env python3
"""
scripts/build_shorts_funnel.py — Shorts-to-Long Video Traffic Siphon Engine
Part of Satyanarayan Studio: shorts-to-longform-funnel

Decomposes long-form videos into 38s curiosity-trap Shorts specifically engineered
to funnel viewers to the YouTube 'Related Video' long-form button.
"""

import os
import sys
import json
import argparse
from PIL import Image, ImageDraw

def create_shorts_funnel(topic, long_video_url_or_title, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Calibrated 38-second Curiosity Trap Script (LINES.tsv)
    lines_content = (
        f"क्या आप जानते हैं कि {topic} के बारे में पूरी दुनिया से क्या छिपाया गया?\t0.4\n"
        f"सबको लगता है कि यह सिर्फ एक आम बात है, लेकिन 1971 के एक खुफिया फैसले ने सब बदल दिया।\t0.35\n"
        f"जब आप इसके पीछे की असली वजह जानेंगे, तो आपके पैरों तले ज़मीन खिसक जाएगी।\t0.45\n"
        f"लेकिन असली चौंकाने वाला सच क्या है? पूरा सच जानने के लिए अभी नीचे दिए गए बटन पर क्लिक करें!\t0.5\n"
    )
    
    lines_file = os.path.join(output_dir, "LINES.tsv")
    with open(lines_file, 'w', encoding='utf-8') as f:
        f.write(lines_content)
        
    # 2. Generate 9:16 Bouncing Arrow Call-to-Action Graphic (1080x1920)
    cta_img_path = os.path.join(output_dir, "CTA_Related_Video_Overlay.png")
    img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Bottom callout box right above YouTube Shorts Related Video button area
    bx1, by1, bx2, by2 = 80, 1420, 1000, 1560
    draw.rounded_rectangle([bx1, by1, bx2, by2], radius=24, fill=(255, 220, 0, 240), outline=(0, 0, 0, 255), width=6)
    draw.text((120, 1450), "👇 FULL UNTOLD STORY HERE 👇", fill=(0, 0, 0))
    draw.text((160, 1500), "Click 'Related video' button below", fill=(40, 40, 40))
    
    img.save(cta_img_path)
    
    manifest = {
        "topic": topic,
        "target_long_video": long_video_url_or_title,
        "lines_file": lines_file,
        "cta_overlay_graphic": cta_img_path,
        "youtube_setting": "In YouTube Studio Shorts editor, set 'Related video' to your master long-form video."
    }
    
    out_json = os.path.join(output_dir, "funnel_manifest.json")
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
        
    print(f"✅ Shorts-to-Longform Funnel Kit Ready in {output_dir}")
    return manifest

def main():
    parser = argparse.ArgumentParser(description="Shorts-to-Long Video Traffic Siphon Engine")
    parser.add_argument("--topic", "-t", required=True, help="Video topic")
    parser.add_argument("--long_video", "-l", required=True, help="Long video title or URL")
    parser.add_argument("--output_dir", "-o", required=True, help="Output directory")
    args = parser.parse_args()
    
    create_shorts_funnel(args.topic, args.long_video, args.output_dir)

if __name__ == "__main__":
    main()
