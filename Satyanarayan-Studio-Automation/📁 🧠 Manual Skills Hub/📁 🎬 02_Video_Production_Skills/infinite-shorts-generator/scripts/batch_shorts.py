#!/usr/bin/env python3
"""
scripts/batch_shorts.py — 1-Click Multi-Angle Infinite 9:16 Shorts/Reels Batch Engine
Part of Satyanarayan Studio: infinite-shorts-generator

Decomposes any core topic into 5 viral 9:16 vertical short-form productions,
generating complete isolated project structures, calibrated scripts, LINES.tsv,
SHOTS.json, and EDIT.json manifests conforming to Rule 1.6.
"""

import os
import sys
import json
import argparse

ANGLES = [
    {
        "id": "01_Paradox_Hook",
        "angle_name": "The Paradox Hook",
        "framework": "Challenges common sense truth, instant cognitive dissonance.",
        "hook_template": "{topic} के बारे में वो सच जो 99% लोग कभी नहीं मानेंगे...",
        "style": "sticker"
    },
    {
        "id": "02_Actionable_Rule",
        "angle_name": "The Actionable 30s Hack",
        "framework": "High-utility actionable psychological or tactical life rule.",
        "hook_template": "अगली बार जब {topic} का सामना हो, तो सिर्फ यह एक ट्रिक आजमाना...",
        "style": "documentary"
    },
    {
        "id": "03_Dark_Origin",
        "angle_name": "The Dark Origin / Conspiracy",
        "framework": "Historical origin and hidden psychological manipulation.",
        "hook_template": "साल 1971 में एक ऐसा फैसला लिया गया जिसने {topic} की पूरी दुनिया बदल दी...",
        "style": "noir"
    },
    {
        "id": "04_Mind_Trap",
        "angle_name": "The Subconscious Trap",
        "framework": "Direct personal confrontation: How your brain is tricking you.",
        "hook_template": "क्या आप जानते हैं कि आपका दिमाग हर रोज़ {topic} में आपको धोखा दे रहा है?",
        "style": "sticker"
    },
    {
        "id": "05_What_If_Loop",
        "angle_name": "The 'What If' Infinite Loop",
        "framework": "High-stakes thought experiment with seamless cliffhanger loop.",
        "hook_template": "सोचिए अगर कल सुबह अचानक {topic} हमेशा के लिए गायब हो जाए?",
        "style": "cinematic"
    }
]

def generate_lines_tsv(topic, angle):
    """Generates a 35-42s high-retention spoken prose LINES.tsv for the angle."""
    clean_topic = topic.strip()
    
    if angle["id"] == "01_Paradox_Hook":
        lines = [
            (f"{clean_topic} के बारे में वो सच जो 99% लोग कभी नहीं मानेंगे।", 0.45),
            ("हम सब सोचते हैं कि जो चीज़ हमारे हाथ में है, उसकी अपनी एक असली कीमत है।", 0.35),
            ("लेकिन हकीकत में, इसकी कीमत सिर्फ इसलिए है क्योंकि हम सबने मिलकर उस पर यकीन किया है।", 0.50),
            ("अगर कल सुबह पूरी दुनिया उस भरोसे को तोड़ दे, तो यह सिर्फ एक मामूली कचरा बनकर रह जाएगा।", 0.40),
            ("तो असली सवाल यह है: क्या आप चीज़ों की कद्र करते हैं, या सिर्फ अपने दिमाग के इस भ्रम की?", 0.60)
        ]
    elif angle["id"] == "02_Actionable_Rule":
        lines = [
            (f"अगली बार जब {clean_topic} का सामना हो, तो सिर्फ यह 30 सेकंड का नियम याद रखना।", 0.45),
            ("ज्यादातर लोग पहली ही सेकंड में पैनिक होकर गलत फैसला ले लेते हैं।", 0.35),
            ("न्यूरोसाइंस कहती है कि आपके दिमाग का इमोशनल हिस्सा सिर्फ 6 सेकंड तक हावी रहता है।", 0.40),
            ("अगर आप उस 6 सेकंड के तूफ़ान को चुपचाप निकाल दें, तो आपका लॉजिकल दिमाग कंट्रोल ले लेता है।", 0.40),
            ("इसे आज ही आज़मा कर देखिए, और खुद फर्क महसूस कीजिए।", 0.60)
        ]
    elif angle["id"] == "03_Dark_Origin":
        lines = [
            (f"साल 1971 में एक ऐसा फैसला हुआ, जिसने {clean_topic} की बुनियाद हमेशा के लिए हिला दी।", 0.45),
            ("बंद कमरों के पीछे दुनिया के सबसे ताकतवर लोगों ने वो नियम बदल दिए जो सदियों से चल रहे थे।", 0.40),
            ("उन्होंने एक ऐसी व्यवस्था बनाई जहां असली दौलत को सिर्फ कागज़ी वादों से बदल दिया गया।", 0.40),
            ("और आम इंसान को यह अहसास भी नहीं हुआ कि उसकी मेहनत की असली ताकत धीरे-धीरे छीनी जा रही है।", 0.45),
            ("यह कोई इत्तेफाक नहीं था, बल्कि इतिहास का सबसे बड़ा सोची-समझी बाज़ी थी।", 0.60)
        ]
    elif angle["id"] == "04_Mind_Trap":
        lines = [
            (f"क्या आप जानते हैं कि आपका दिमाग हर रोज़ {clean_topic} में आपको धोखा दे रहा है?", 0.45),
            ("जब भी आप इसे देखते हैं, आपके दिमाग में डोपामिन का एक अचानक स्पाइक बनता है।", 0.35),
            ("मार्केटर्स और सिस्टम को आपकी इसी इंसानी कमज़ोरी की सबसे गहरी समझ है।", 0.40),
            ("वे आपको यकीन दिलाते हैं कि खुशी बस एक कदम दूर है, जबकि असल में वो सिर्फ एक लूप है।", 0.45),
            ("अब फैसला आपका है: क्या आप इस खेल के मोहरे बनेंगे, या इसके खिलाड़ी?", 0.60)
        ]
    else: # 05_What_If_Loop
        lines = [
            (f"सोचिए अगर कल सुबह अचानक {clean_topic} पूरी दुनिया से हमेशा के लिए गायब हो जाए?", 0.45),
            ("पहले 24 घंटों में पूरी दुनिया का मॉडर्न सिस्टम पूरी तरह से ठप हो जाएगा।", 0.40),
            ("दुकानों के शटर गिर जाएंगे, सर्वर बंद हो जाएंगे, और समाज की सारी व्यवस्था चरमरा जाएगी।", 0.40),
            ("लेकिन सबसे हैरान करने वाली बात जानते हैं क्या होगी?", 0.50),
            ("इंसान फिर से उसी पुरानी चीज़ पर लौट आएगा, क्योंकि हम सब जानते हैं कि...", 0.30)
        ]
        
    tsv_content = ""
    for text, pause in lines:
        tsv_content += f"{text}\t{pause}\n"
    return tsv_content

def generate_shots_json(topic, angle):
    """Generates 9:16 vertical shot plan with Google Flow prompt blueprints."""
    style = angle["style"]
    shots = [
        {
            "id": "shot_01_hook",
            "archetype": "extreme_close_up",
            "aspect": "9:16",
            "subject": f"Dramatic focal object representing {topic}",
            "action": "Electric neon rim light, macro focus with dynamic tilt",
            "lighting": "High-contrast chiaroscuro, cyan and warm amber rim highlights",
            "prompt": f"Dramatic cinematic 9:16 vertical shot of {topic}, high contrast, intense rim light, 35mm lens, depth of field, tactile textures, ultra high quality, clean negative space for text",
            "purpose": "3-second attention hook"
        },
        {
            "id": "shot_02_tension",
            "archetype": "medium_shot",
            "aspect": "9:16",
            "subject": "Minimalist character or symbolic apparatus",
            "action": "Tension build, dynamic shadow cast across surface",
            "lighting": "Moody directional lighting, 45 degree angle",
            "prompt": f"Stylized {style} illustration of tension regarding {topic}, 9:16 vertical composition, bold tactile details, clean background, sharp outlines, isolated on dark textured background",
            "purpose": "Act 2 narrative progression"
        },
        {
            "id": "shot_03_climax",
            "archetype": "hero_shot",
            "aspect": "9:16",
            "subject": "The ultimate truth revealed",
            "action": "Dramatic slow camera push, vibrant explosive highlight",
            "lighting": "Fiery golden hour backlight with volumetric dust motes",
            "prompt": f"Heroic revelation scene about {topic}, 9:16 vertical, dramatic visual metaphor, striking color contrast, cinematic composition, award-winning lighting",
            "purpose": "Climax and resolution"
        }
    ]
    return {"shots": shots}

def generate_edit_json(topic, angle):
    """Generates 9:16 mobile-optimized EDIT.json configuration."""
    return {
        "style": angle["style"],
        "aspect": "9:16",
        "fps": 30,
        "captions": "auto",
        "scenes": [
            {
                "id": "sc01",
                "at": "@01",
                "layout": "hero",
                "camera": "punch_in",
                "items": [
                    {"type": "kicker", "text": f"{angle['angle_name'].upper()}"},
                    {"type": "title", "text": f"{topic} का सच", "at": 0.2},
                    {"type": "asset", "name": "shot_01_hook", "slot": "center", "at": 0.4}
                ]
            },
            {
                "id": "sc02",
                "at": "@03",
                "layout": "duo",
                "camera": "drift",
                "items": [
                    {"type": "keyword", "text": "THE HIDDEN TRUTH", "slot": "label", "box": "marker"},
                    {"type": "asset", "name": "shot_02_tension", "slot": "right", "at": 0.3}
                ]
            },
            {
                "id": "sc03",
                "at": "@05",
                "layout": "focus",
                "camera": "punch_in",
                "items": [
                    {"type": "title", "text": "अब फैसला आपका है", "at": 0.2},
                    {"type": "asset", "name": "shot_03_climax", "slot": "center", "at": 0.4}
                ]
            }
        ]
    }

def create_batch_projects(topic, master_dir):
    """
    Creates 5 distinct isolated project folders conforming to Rule 1.6:
    '1 Video = 1 Master Folder' Architecture Law.
    """
    os.makedirs(master_dir, exist_ok=True)
    generated_projects = []
    
    print("\n" + "=" * 68)
    print("  🚀 INFINITE SHORTS GENERATOR // 1-CLICK 5-ANGLE BATCH DISPATCH")
    print("=" * 68)
    print(f"  • Master Topic: {topic}")
    print(f"  • Output Root:  {master_dir}")
    print("-" * 68)
    
    for i, angle in enumerate(ANGLES):
        folder_name = f"Short_{i+1:02d}_{angle['id']}"
        proj_dir = os.path.join(master_dir, folder_name)
        
        # 5 Strict Rule 1.6 Subfolders
        subfolders = [
            "01_Video",
            "02_Thumbnails",
            "03_Audio",
            "04_Assets",
            "05_Script_and_Project_Files"
        ]
        for sub in subfolders:
            os.makedirs(os.path.join(proj_dir, sub), exist_ok=True)
            
        script_dir = os.path.join(proj_dir, "05_Script_and_Project_Files")
        
        # 1. LINES.tsv
        lines_content = generate_lines_tsv(topic, angle)
        with open(os.path.join(script_dir, "LINES.tsv"), 'w', encoding='utf-8') as f:
            f.write(lines_content)
            
        # 2. SHOTS.json
        shots_data = generate_shots_json(topic, angle)
        with open(os.path.join(script_dir, "SHOTS.json"), 'w', encoding='utf-8') as f:
            json.dump(shots_data, f, indent=2, ensure_ascii=False)
            
        # 3. EDIT.json
        edit_data = generate_edit_json(topic, angle)
        with open(os.path.join(script_dir, "EDIT.json"), 'w', encoding='utf-8') as f:
            json.dump(edit_data, f, indent=2, ensure_ascii=False)
            
        # 4. METADATA.json
        meta_data = {
            "title": f"{topic}: {angle['angle_name']} (9:16 Shorts)",
            "angle": angle["angle_name"],
            "hook_framework": angle["framework"],
            "target_duration": "38s",
            "aspect_ratio": "9:16",
            "style": angle["style"]
        }
        with open(os.path.join(script_dir, "METADATA.json"), 'w', encoding='utf-8') as f:
            json.dump(meta_data, f, indent=2, ensure_ascii=False)
            
        generated_projects.append(proj_dir)
        print(f"  ✅ Created Short #{i+1}: [{angle['angle_name']}]")
        print(f"     📁 Path: {proj_dir}")
        print(f"     📜 Hook: {angle['hook_template'].format(topic=topic)}")
        
    print("=" * 68)
    print(f"  ✨ All 5 Shorts Projects successfully initialized with 100% Rule 1.6 isolation!")
    print("=" * 68 + "\n")
    return generated_projects

def main():
    parser = argparse.ArgumentParser(description="1-Click Multi-Angle Infinite 9:16 Shorts Batch Engine")
    parser.add_argument("--topic", "-t", required=True, help="Core concept or topic (e.g. 'Placebo Effect')")
    parser.add_argument("--output_dir", "-o", default="/storage/emulated/0/Satyanarayan_Studio/Batch_Shorts",
                        help="Root directory for batch projects")
    args = parser.parse_args()
    
    clean_topic_slug = args.topic.replace(" ", "_").replace("/", "_")
    target_dir = os.path.join(args.output_dir, f"Batch_{clean_topic_slug}")
    
    create_batch_projects(args.topic, target_dir)

if __name__ == "__main__":
    main()
