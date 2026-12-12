#!/usr/bin/env python3
"""
scripts/generate_hype_kit.py — Day 1 Velocity & Algorithmic Hype Engine
Part of Satyanarayan Studio: youtube-community-hype-machine

Generates pre-launch community posts, viral 4-option dilemma polls,
pinned debate comments, and square 1080x1080 teaser cards.
"""

import os
import sys
import json
import argparse
from PIL import Image, ImageDraw

def generate_hype_package(topic, video_title, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. 48-Hour Pre-Launch Community Post + Poll
    post_48h = {
        "timing": "48 Hours Before Video Premiere",
        "post_text": f"🚨 [CLASSIFIED INVESTIGATION]\n\nक्या आप जानते हैं कि {topic} के पीछे एक ऐसा सच छिपा है जो 99% लोगों को कभी नहीं बताया जाता?\n\nपरसों शाम ठीक 6:00 बजे पूरा सच सामने आ रहा है। तब तक नीचे पोल में अपना जवाब दीजिए 👇",
        "poll_question": f"{topic} को लेकर आपकी सबसे बड़ी राय क्या है?",
        "poll_options": [
            "100% सरकार और बैंकों का एक सोची-समझी बाज़ी",
            "सिर्फ लोगों का अपना दिमागी वहम",
            "मुझे इसके असली सच के बारे में कुछ नहीं पता",
            "मुझे लगता है कि सिस्टम बिल्कुल सही है"
        ]
    }
    
    # 2. 2-Hour Launch Countdown Post
    post_2h = {
        "timing": "2 Hours Before Premiere",
        "post_text": f"⏳ सिर्फ 2 घंटे बाकी हैं!\n\n'{video_title}' का प्रीमियर आज ठीक 6:00 PM पर लाइव हो रहा है।\nहेडफोन तैयार रखिए—आज कुछ ऐसा खुलासा होगा जो आपकी सोच हमेशा के लिए बदल देगा।\n\nप्रीमियर रिमाइंडर सेट करें: [LINK]"
    }
    
    # 3. Pinned First Comment (Debate Starter for Comment Velocity)
    pinned_comment = {
        "text": f"📌 इस वीडियो को देखने के बाद एक ईमानदार जवाब दीजिए:\nक्या आप अपनी ज़िंदगी में {topic} के इस जाल से कभी बाहर निकल पाए हैं, या आप भी अनजाने में इसका हिस्सा बने हुए हैं?\n\n(सबसे दिलचस्प और विचारोत्तेजक कमेंट को मैं खुद हार्ट और पिन करूँगा!)"
    }
    
    # 4. Generate Square 1080x1080 Teaser Card
    card_path = os.path.join(output_dir, "Community_Teaser_1080x1080.jpg")
    img = Image.new("RGB", (1080, 1080), (18, 18, 20))
    draw = ImageDraw.Draw(img)
    # Background accents
    draw.rounded_rectangle([60, 60, 1020, 1020], radius=32, outline=(255, 60, 60), width=6)
    draw.text((120, 140), "CLASSIFIED DOSSIER", fill=(255, 60, 60))
    draw.text((120, 240), f"THE UNTOLD TRUTH OF\n{topic.upper()}", fill=(255, 255, 255))
    draw.rounded_rectangle([120, 840, 500, 930], radius=16, fill=(255, 220, 0))
    draw.text((150, 868), "COMING SOON", fill=(0, 0, 0))
    img.save(card_path, quality=92)
    
    package = {
        "topic": topic,
        "video_title": video_title,
        "pre_launch_48h": post_48h,
        "countdown_2h": post_2h,
        "pinned_first_comment": pinned_comment,
        "teaser_card_image": card_path
    }
    
    out_json = os.path.join(output_dir, "community_hype_manifest.json")
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(package, f, indent=2, ensure_ascii=False)
        
    print(f"✅ Community Hype Kit Ready in {output_dir}")
    return package

def main():
    parser = argparse.ArgumentParser(description="Day 1 Velocity & Algorithmic Hype Engine")
    parser.add_argument("--topic", "-t", required=True, help="Video topic")
    parser.add_argument("--title", required=True, help="Video Title")
    parser.add_argument("--output_dir", "-o", required=True, help="Output directory")
    args = parser.parse_args()
    
    generate_hype_package(args.topic, args.title, args.output_dir)

if __name__ == "__main__":
    main()
