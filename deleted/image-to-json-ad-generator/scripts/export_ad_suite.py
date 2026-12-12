#!/usr/bin/env python3
"""
Ad Suite Exporter: Exports complete ad briefs, video storyboards, and multi-angle prompts
into Markdown presentation decks and CSV copy tables.
"""

import sys
import os
import json
import argparse
from engine import generate_multi_angle_prompts, generate_ad_campaign

def export_markdown_deck(subject, output_path):
    prompts = generate_multi_angle_prompts(subject)
    ads = generate_ad_campaign(subject)

    md = f"""# 📦 Commercial Ad Suite & Visual Direction Deck: {subject}

## 🎯 1. Multi-Angle & Turnaround Prompts
"""
    for k, v in prompts.items():
        md += f"""### 📷 {v['name']}
- **Camera Angle**: `{v['camera_angle']}`
- **Aspect Ratio**: `{v['aspect_ratio']}`
- **Lighting**: `{v['lighting']}`
- **Prompt**:
  > `{v['prompt']}`
- **Negative Prompt**:
  > `{v['negative_prompt']}`

---
"""

    md += """## 🚀 2. High-Converting Ad Creative Campaign
"""
    for k, v in ads.items():
        md += f"""### 📢 {v['platform']}
- **Visual Direction**: {v['visual_direction']}
"""
        if "hook_headline" in v:
            md += f"- **Headline**: **{v['hook_headline']}**\n"
        if "on_screen_hook" in v:
            md += f"- **On-Screen Hook**: *"{v['on_screen_hook']}"*\n"
        if "primary_copy" in v:
            md += f"- **Primary Copy**: {v['primary_copy']}\n"
        if "spoken_script" in v:
            md += f"- **Spoken Dialogue**: {v['spoken_script']}\n"
        if "callouts" in v:
            md += "- **Callout Feature Pointers**:\n"
            for c in v["callouts"]:
                md += f"  - [x] {c}\n"
        md += f"- **CTA**: **{v['cta']}**\n\n---\n"

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"✅ Exported full Ad Suite Deck to: {output_path}")

def main():
    parser = argparse.ArgumentParser(description="Export Ad Suite Deck")
    parser.add_argument("subject", nargs="?", default="Luxury Matte Black Wireless Headphones")
    parser.add_argument("--output", "-o", default="outputs/ad_campaign_deck.md")
    args = parser.parse_args()
    
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    export_markdown_deck(args.subject, args.output)

if __name__ == "__main__":
    main()
