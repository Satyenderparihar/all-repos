#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""generate_flow_thumbnail_prompt.py:
All-Thumbnail-Skills Master Google Flow Prompt Engine for Satyanarayan Studio.

Synthesizes principles from ALL 13 thumbnail skills:
- ai-character-consistency-studio (Exact creator likeness, aviator glasses, 7 signature poses)
- ai-camera-lens-optics-director (85mm f/1.4 prime, chiaroscuro lighting, anamorphic rim light)
- visual-metaphor-architect (Single tangible hero curiosity prop with contact shadows)
- ab-split-test-factory & viral-thumbnail-ab-variant-cloner (3 psychological color variants)
- youtube-ctr-neural-simulator (Luminance contrast > 3.5:1, 45% negative space for text)
- vintage-analog-print-tactility (Analog grain, real skin texture, zero plastic AI look)
- 01_Master_16x9_Thumbnail_Engine & 02_Master_9x16_Reel_Shorts_Cover (Post-production sync)
"""

import os
import sys
import json
import argparse

POSES = {
    "investigator": {
        "name": "Investigative Probe",
        "description": "Leaning forward slightly toward the camera with an intense, piercing investigative gaze, head tilted slightly, one hand thoughtfully touching his chin, exuding sharp analytical curiosity.",
        "placement": "Subject framed on the right third (x=0.75), gazing intensely towards the left."
    },
    "pointing": {
        "name": "Direct Discovery Point",
        "description": "Extending one hand forward pointing directly toward the hero prop or open space, alert urgent expression, wide engaging eyes, commanding immediate viewer attention.",
        "placement": "Subject framed on the right third (x=0.75), pointing towards the empty space on the left."
    },
    "shocked": {
        "name": "Disbelief & Revelation",
        "description": "Expression of jaw-dropping disbelief and sudden revelation, eyebrows raised high, eyes wide with shocking insight, one hand held near his cheek in genuine surprise.",
        "placement": "Subject framed on the right third (x=0.75), looking toward the left with genuine astonishment."
    },
    "financial_analyst": {
        "name": "Forensic Analyst",
        "description": "Stern, sharp analytical frown, inspecting a confidential document or financial metric, piercing serious expression, holding evidence close with intense forensic focus.",
        "placement": "Subject framed on the left third (x=0.25), holding evidence towards center-right."
    },
    "thinking": {
        "name": "Deep Paradox Contemplation",
        "description": "Resting chin gently on closed fist, eyes looking thoughtfully upward at a 45-degree angle, deep philosophical contemplation of an unsolvable paradox.",
        "placement": "Subject framed on the right third (x=0.75), looking up and across towards upper-left."
    },
    "warning": {
        "name": "Urgent Stop / Warning",
        "description": "Holding one open palm firmly toward the camera in a decisive 'STOP' gesture, direct grave expression, piercing eye contact cautioning the audience against a fatal mistake.",
        "placement": "Subject framed on the right third (x=0.75), palm angled toward center."
    },
    "tech_explainer": {
        "name": "Confident Master Explainer",
        "description": "Confident, knowing slight smile, one hand gracefully framing the negative space as if presenting an invisible breakthrough, friendly yet authoritative demeanor.",
        "placement": "Subject framed on the right third (x=0.75), open gesture towards left."
    }
}

COLOR_VARIANTS = {
    "amber": {
        "name": "Variant A: Electric Amber / Golden Truth",
        "lighting": "Warm tungsten key light with a dramatic golden amber rim backlight slicing along the subject's silhouette. Subtle warm golden vignette glow radiating softly behind the subject against the dark charcoal wall.",
        "hex_accent": "#F59E0B",
        "niche": "Mindset, Psychology, Habits, Japanese Wisdom, Wealth Philosophy"
    },
    "cyan": {
        "name": "Variant B: Neon Cyan / High-Tech Future",
        "lighting": "High-contrast cool white key light with an electric neon cyan rim backlight accentuating the subject's jawline and shoulder. Subtle cybernetic teal vignette glow against deep slate.",
        "hex_accent": "#06B6D4",
        "niche": "AI, Science, Technology, Future Systems, High-Tech Systems"
    },
    "crimson": {
        "name": "Variant C: Blood Crimson / Scam & Danger Noir",
        "lighting": "Deep chiaroscuro moody low-key lighting with a piercing blood crimson red rim backlight casting sharp dramatic edge shadows. Dark charcoal shadows with high forensic tension.",
        "hex_accent": "#EF4444",
        "niche": "Dark Psychology, Financial Exposes, Scams, Corporate Crimes, Warnings"
    }
}

DEFAULT_NEGATIVE_PROMPT = (
    "cartoon, anime, 3D render, CGI, doll-like skin, plastic smoothing, airbrushed, "
    "distorted face, blurry eyes, missing glasses, extra limbs, extra fingers, mutated hands, "
    "text, typography, letters, watermark, signature, logo, "
    "chaotic background clutter, messy room, random electronic gadgets, neon signs, "
    "overexposed, flat lighting, low resolution, artifacts"
)

def build_prompt(topic: str, pose_key: str = "investigator", color_key: str = "amber", 
                 hero_prop: str = "", ratio: str = "16:9", negative_space_side: str = "left"):
    """Generate the complete Google Flow prompt adhering to all thumbnail production laws."""
    pose = POSES.get(pose_key, POSES["investigator"])
    color = COLOR_VARIANTS.get(color_key, COLOR_VARIANTS["amber"])
    
    aspect_desc = "16:9 widescreen YouTube documentary thumbnail composition" if ratio == "16:9" else "9:16 vertical Instagram Reel and Shorts thumbnail cover composition"
    
    prompt_parts = []
    
    # 1. Subject & Creator Consistency Core
    prompt_parts.append(
        "Award-winning cinematic documentary studio portrait of an authentic young South Asian male creator "
        "(reference: sleek modern wire-rimmed aviator glasses, natural subtle facial stubble, clean sharp grooming, "
        "wearing a premium minimalist matte dark charcoal crewneck sweatshirt)."
    )
    
    # 2. Pose & Expression
    prompt_parts.append(pose["description"])
    
    # 3. Framing & Spatial Placement (Rule of Thirds)
    prompt_parts.append(
        f"{pose['placement']} Master {aspect_desc}."
    )
    
    # 4. Hero Curiosity Prop (if specified)
    if hero_prop:
        prompt_parts.append(
            f"Focal hero element: A highly detailed, hyper-realistic {hero_prop}, "
            "rendered with tactile material textures, authentic light reflections, and a crisp natural contact shadow."
        )
    
    # 5. Lighting & Color Atmosphere
    prompt_parts.append(color["lighting"])
    
    # 6. Negative Space & Clean Studio Law (Rule 1.3)
    if negative_space_side == "left":
        ns_desc = "The entire left 45% of the frame is completely clean, uncluttered, solid textured dark charcoal wall"
    else:
        ns_desc = "The entire right 45% of the frame is completely clean, uncluttered, solid textured dark charcoal wall"
    
    prompt_parts.append(
        f"{ns_desc} with a soft gradient falloff, strictly dedicated as high-contrast negative space for post-production graphic typography. "
        "Strictly ZERO extra gadgets, zero chaotic background furniture, zero random clutter."
    )
    
    # 7. Lens Optics & Analog Photographic Tactility
    prompt_parts.append(
        "Shot on 85mm f/1.4 documentary portrait prime lens at f/2.0. "
        "Shallow cinematic depth of field with buttery smooth background blur, hyper-sharp eye focus, "
        "natural authentic human skin pores, subtle analog 35mm film grain, 8K ultra-sharp clarity, broadcast color grade."
    )
    
    full_prompt = " ".join(prompt_parts)
    return full_prompt, color, pose

def generate_spec(topic: str, pose_key: str = "investigator", color_key: str = "amber",
                  hero_prop: str = "", ratio: str = "16:9", headline: str = "", badge: str = ""):
    """Generate the full thumbnail production package combining Flow prompt and typography spec."""
    prompt, color_data, pose_data = build_prompt(
        topic=topic,
        pose_key=pose_key,
        color_key=color_key,
        hero_prop=hero_prop,
        ratio=ratio
    )
    
    spec = {
        "topic": topic,
        "ratio": ratio,
        "pose": {
            "key": pose_key,
            "name": pose_data["name"]
        },
        "color_variant": {
            "key": color_key,
            "name": color_data["name"],
            "hex_accent": color_data["hex_accent"]
        },
        "hero_prop": hero_prop,
        "google_flow": {
            "model": "Banana Nano 2.1 / Imagen 3",
            "prompt": prompt,
            "negative_prompt": DEFAULT_NEGATIVE_PROMPT,
            "reference_images": [
                "/data/user/0/com.termux/files/home/face_portrait.jpg",
                "/data/user/0/com.termux/files/home/.gemini/config/creator_character_sheet/face_portrait_close_up.jpg"
            ]
        },
        "typography_plan": {
            "headline": headline or topic.upper(),
            "badge": badge or "सीक्रेट!",
            "style": "box",
            "suggested_command_16x9": (
                f'python scripts/thumbnail.py --base "<flow_raw_image>.png" '
                f'--out "01_Master_YouTube_Thumbnail_16x9.png" '
                f'--headline "{headline or topic}" --badge "{badge or "सीक्रेट"}" --style box'
            ),
            "suggested_command_9x16": (
                f'python scripts/reel_cover.py --base "<flow_raw_image>.png" '
                f'--out "02_Master_Shorts_Reel_Cover_9x16.jpg" '
                f'--headline "{headline or topic}" --badge "{badge or "सीक्रेट"}"'
            )
        }
    }
    return spec

def main():
    parser = argparse.ArgumentParser(description="Satyanarayan Studio Master Google Flow Thumbnail Prompt Engine")
    parser.add_argument("--topic", required=True, help="Video topic or concept")
    parser.add_argument("--pose", choices=list(POSES.keys()), default="investigator", help="Host pose & expression")
    parser.add_argument("--color", choices=list(COLOR_VARIANTS.keys()), default="amber", help="Color psychology variant")
    parser.add_argument("--prop", default="", help="Hero curiosity prop description (e.g., 'vintage gold pocket watch with glowing hands')")
    parser.add_argument("--ratio", choices=["16:9", "9:16"], default="16:9", help="Aspect ratio")
    parser.add_argument("--headline", default="", help="Headline text for viral-thumbnail-master")
    parser.add_argument("--badge", default="", help="Badge label (Devanagari or English)")
    parser.add_argument("--out_dir", default="", help="Directory to save FLOW_PROMPT.txt and THUMBNAIL_SPEC.json")
    
    args = parser.parse_args()
    
    spec = generate_spec(
        topic=args.topic,
        pose_key=args.pose,
        color_key=args.color,
        hero_prop=args.prop,
        ratio=args.ratio,
        headline=args.headline,
        badge=args.badge
    )
    
    print("\n" + "=" * 80)
    print("🎬 SATYANARAYAN STUDIO — MASTER GOOGLE FLOW THUMBNAIL PROMPT")
    print("=" * 80)
    print(f"\n📌 Topic: {spec['topic']}")
    print(f"🎭 Pose: {spec['pose']['name']}")
    print(f"🎨 Palette: {spec['color_variant']['name']} ({spec['color_variant']['hex_accent']})")
    print(f"📐 Aspect Ratio: {spec['ratio']}")
    if spec['hero_prop']:
        print(f"🔍 Hero Prop: {spec['hero_prop']}")
        
    print("\n" + "-" * 80)
    print("🚀 GOOGLE FLOW MASTER PROMPT (Copy or Auto-Dispatch):")
    print("-" * 80)
    print(spec["google_flow"]["prompt"])
    print("-" * 80)
    
    print("\n🛡️ NEGATIVE PROMPT:")
    print(spec["google_flow"]["negative_prompt"])
    
    print("\n🏷️ STEP 2 TYPOGRAPHY OVERLAY PLAN (viral-thumbnail-master):")
    if spec['ratio'] == '16:9':
        print("  Command: " + spec["typography_plan"]["suggested_command_16x9"])
    else:
        print("  Command: " + spec["typography_plan"]["suggested_command_9x16"])
    print("=" * 80 + "\n")
    
    if args.out_dir:
        os.makedirs(args.out_dir, exist_ok=True)
        prompt_file = os.path.join(args.out_dir, "FLOW_THUMBNAIL_PROMPT.txt")
        spec_file = os.path.join(args.out_dir, "THUMBNAIL_SPEC.json")
        with open(prompt_file, "w", encoding="utf-8") as f:
            f.write(spec["google_flow"]["prompt"])
        with open(spec_file, "w", encoding="utf-8") as f:
            json.dump(spec, f, indent=2, ensure_ascii=False)
        print(f"💾 Saved Prompt to: {prompt_file}")
        print(f"💾 Saved Spec to:   {spec_file}\n")

if __name__ == "__main__":
    main()
