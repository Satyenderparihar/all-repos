#!/usr/bin/env python3
"""
Satyanarayan Mobile Studio: Image-to-JSON Prompt & Multi-Angle Ad Creative Engine
Extracts visual parameters into structured JSON, generates multi-angle camera prompts, and synthesizes ad creatives.
"""
import sys
import json
import argparse

def generate_multi_angle_prompts(subject_name, material_style="Matte Aluminum & Leather", accent_color="Champagne Gold"):
    return {
        "side_view_profile": {
            "name": "90-degree Lateral Side Profile",
            "prompt": f"Strict 90-degree lateral side profile of {subject_name} with {material_style} and {accent_color} accents. Flat orthographic perspective, crisp silhouette edges, subtle rim lighting, neutral studio background, 8k resolution, uncompressed photorealism.",
            "negative_prompt": "angled view, 3/4 perspective, front view, distorted geometry, blurred edges",
            "aspect_ratio": "1:1",
            "camera_angle": "90° Lateral Profile"
        },
        "turnaround_sheet": {
            "name": "4-Angle Turnaround Sheet",
            "prompt": f"Industrial design product turnaround sheet of {subject_name}: Front view, 90-degree left profile, 90-degree right profile, and rear view. Consistent scale, uniform studio lighting, seamless white background.",
            "negative_prompt": "inconsistent proportions, perspective skew, overlapping artifacts",
            "aspect_ratio": "16:9",
            "camera_angle": "Orthographic 4-View Grid"
        },
        "isometric_hero": {
            "name": "45-degree Dynamic Hero",
            "prompt": f"Dynamic 45-degree low-angle floating shot of {subject_name}. Dramatic {accent_color} edge lighting, deep contrast, soft grounding shadow, commercial product photography, 8k.",
            "negative_prompt": "flat lighting, overexposed, low detail, washed out colors",
            "aspect_ratio": "4:5",
            "camera_angle": "45° Isometric Hero"
        },
        "top_down_flatlay": {
            "name": "Top-Down Knolling Flat Lay",
            "prompt": f"Direct 90-degree overhead top-down flat lay shot of {subject_name}, neat minimalist geometric arrangement, soft diffused daylight, studio table texture.",
            "negative_prompt": "tilted angle, harsh shadows, messy composition",
            "aspect_ratio": "1:1",
            "camera_angle": "0° Overhead Top-Down"
        }
    }

def generate_ad_campaign(subject_name):
    return {
        "format_1_feature_callout": {
            "platform": "Instagram / Facebook Feed (4:5)",
            "visual_direction": "90-degree side profile with floating callout pointers highlighting key premium materials.",
            "headline": f"Redefining Comfort with {subject_name}.",
            "primary_copy": f"Engineered down to the millimeter. Experience aerospace-grade materials with zero fatigue.",
            "cta": "Shop Now - Exclusive Launch Offer"
        },
        "format_2_scroll_stopper_reel": {
            "platform": "Instagram Reels / TikTok (9:16)",
            "visual_direction": "High-speed 3-beat snap cut: Front Hero -> 90-degree Side Profile Zoom -> Macro Hinge Detail.",
            "hook_text": f"Why ordinary {subject_name} designs fail your posture.",
            "primary_copy": "Built from the inside out for seamless all-day performance.",
            "cta": "Swipe Up to Claim Yours"
        },
        "format_3_spec_comparison": {
            "platform": "Instagram Stories / Display Banners",
            "visual_direction": "Side-by-side silhouette comparison: Bulky Generic Alternative vs Ultra-Slim Profile.",
            "headline": "Maximum Power. Zero Bulk.",
            "primary_copy": "Don't settle for yesterday's heavy designs. Upgrade to true ergonomic precision.",
            "cta": "Learn More"
        }
    }

def main():
    parser = argparse.ArgumentParser(description="Image to JSON Prompt & Ad Engine")
    parser.add_argument("subject", nargs="?", default="Matte Black Wireless Headphones", help="Subject name or concept")
    parser.add_argument("--materials", default="Matte Aluminum & Leather", help="Primary materials")
    parser.add_argument("--accent", default="Champagne Gold", help="Accent color")
    args = parser.parse_args()

    data = {
        "subject": args.subject,
        "materials": args.materials,
        "accent": args.accent,
        "angle_prompts": generate_multi_angle_prompts(args.subject, args.materials, args.accent),
        "ad_campaign": generate_ad_campaign(args.subject)
    }
    print(json.dumps(data, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
