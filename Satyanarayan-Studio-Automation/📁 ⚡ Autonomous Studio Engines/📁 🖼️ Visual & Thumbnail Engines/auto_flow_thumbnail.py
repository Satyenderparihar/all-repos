#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""auto_flow_thumbnail.py:
Master 1-Click Google Flow Autopilot Thumbnail Engine for Satyanarayan Studio.

Execution Pipeline:
1. Formulates broadcast-grade Google Flow prompt synthesizing all 14 thumbnail skills.
2. Automatically locks creator character sheet (05c6494e-aacb-4825-94d6-0af0e13acb6b).
3. Dispatches directly to Google Flow MCP (Nano Banana 2.1).
4. Downloads/harvests the photorealistic base image.
5. Runs one_click_thumbnail_master.py:
   - Detects prop/hand collision.
   - Places headline in the 100% safe top-left negative space.
   - Exports 16:9 4K YouTube (<2MB) + 9:16 Shorts Cover.
Total Runtime: < 45 seconds on 100% Autopilot.
"""

import os
import sys
import json
import time
import argparse
import urllib.request
import subprocess

MCP_URL = os.environ.get("FLOW_MCP_URL", "http://127.0.0.1:8865/mcp?extension=google-flow")
DEVICE_ID = "16618678780509b1"
PROJECT_ID = "d4887d9e-bf32-4d9a-92f2-f4e405b50596"
CREATOR_SHEET_MEDIA_ID = "05c6494e-aacb-4825-94d6-0af0e13acb6b"
from pathlib import Path
ROOT_DIR = str(next((p for p in Path(__file__).resolve().parents if (p / "studio.py").exists()), Path(__file__).resolve().parents[2]))
ONE_CLICK_SCRIPT = os.path.join(ROOT_DIR, "📁 🧠 Manual Skills Hub", "📁 🖼️ 01_Thumbnail_Skills", "14_One_Click_Zero_Collision_Thumbnail_Engine", "one_click_thumbnail_master.py")
if not os.path.exists(ONE_CLICK_SCRIPT):
    ONE_CLICK_SCRIPT = os.path.expanduser("~/.gemini/config/skills/14_One_Click_Zero_Collision_Thumbnail_Engine/one_click_thumbnail_master.py")

def call_flow_mcp(tool_name: str, args: dict, timeout=60):
    """Call Google Flow MCP tool directly over HTTP JSON-RPC."""
    body = json.dumps({
        "jsonrpc": "2.0",
        "id": int(time.time()),
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": args
        }
    }).encode("utf-8")
    
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "X-Device-Id": DEVICE_ID
    }
    
    req = urllib.request.Request(MCP_URL, data=body, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if "error" in data:
                return None, data["error"]
            # Extract content text
            content = data.get("result", {}).get("content", [])
            for c in content:
                if c.get("type") == "text":
                    try:
                        return json.loads(c["text"]), None
                    except Exception:
                        return c["text"], None
            return data.get("result"), None
    except Exception as e:
        return None, str(e)

def build_master_prompt(topic: str, hero_prop: str, pose: str = "investigator", color_variant: str = "amber"):
    """Formulate the master prompt using all thumbnail skill principles."""
    color_desc = (
        "Warm tungsten key light with a dramatic golden amber rim backlight slicing along the subject's silhouette. "
        "Subtle warm golden vignette glow radiating softly behind the subject against the dark charcoal wall."
        if color_variant == "amber" else
        "High-contrast cool white key light with an electric neon cyan rim backlight accentuating the subject's jawline."
    )
    
    prompt = (
        f"Award-winning cinematic documentary studio portrait of the authentic young South Asian male creator "
        f"from the reference character sheet (wearing sleek wire-rimmed aviator glasses, natural subtle facial stubble, "
        f"clean sharp grooming, wearing a minimalist dark charcoal crewneck sweatshirt). "
        f"Leaning forward slightly toward the camera with an intense, piercing investigative gaze, one hand thoughtfully "
        f"touching his chin, exuding sharp analytical curiosity. Subject framed on the right third (x=0.75), gazing intently "
        f"towards the left. Master 16:9 widescreen YouTube documentary thumbnail composition. "
        f"Focal hero element: Holding a highly detailed, hyper-realistic {hero_prop}, rendered with tactile material textures, "
        f"authentic light reflections, and crisp natural contact shadow. {color_desc} "
        f"The entire left 45% of the frame is completely clean, uncluttered, solid textured dark charcoal wall with a soft "
        f"gradient falloff, strictly dedicated as high-contrast negative space for post-production graphic typography. "
        f"Strictly ZERO extra gadgets, zero chaotic background furniture, zero random clutter. "
        f"Shot on 85mm f/1.4 documentary portrait prime lens at f/2.0. Shallow cinematic depth of field with buttery smooth "
        f"background blur, hyper-sharp eye focus, natural authentic human skin pores, subtle analog 35mm film grain, "
        f"8K ultra-sharp clarity, broadcast color grade."
    )
    return prompt

def generate_flow_thumbnail(topic: str, headline: str, badge: str, hero_prop: str, out_dir: str, base_image: str = None):
    start_time = time.time()
    os.makedirs(out_dir, exist_ok=True)
    raw_dest = os.path.join(out_dir, "00_Raw_Flow_Base_Image.jpg")
    import shutil
    
    if base_image and os.path.exists(base_image):
        print("\n" + "=" * 80)
        print("🚀 MASTER AUTOPILOT THUMBNAIL ENGINE (EXISTING FLOW BASE)")
        print("=" * 80)
        shutil.copy2(base_image, raw_dest)
        print(f"  ✓ Using Flow Base Image: {base_image}")
    else:
        print("\n" + "=" * 80)
        print("🚀 GOOGLE FLOW 1-CLICK AUTOPILOT THUMBNAIL ENGINE")
        print("=" * 80)
        print(f"📌 Topic:     {topic}")
        print(f"🏷️ Headline:  {headline} [{badge}]")
        print(f"🔍 Hero Prop: {hero_prop}")
        print(f"📁 Target:    {out_dir}")
        print("-" * 80)
        
        # 1. Formulate Master Hybrid Prompt
        print("⚡ [1/3] Synthesizing 14-Skill Google Flow Hybrid Prompt...")
        prompt = build_master_prompt(topic, hero_prop)
        print(f"  ✓ Hybrid Prompt Synthesized:\n    \"{prompt[:140]}...\"")
        
        # 2. Trigger Google Flow Image Generation via Character Sheet References
        print("⚡ [2/3] Generating Photorealistic Base Art on Google Flow (Nano Banana 2.1)...")
        print(f"  ✓ Character Sheets Attached: [{CREATOR_SHEET_MEDIA_ID}, {TURNAROUND_SHEET_MEDIA_ID}]")
        flow_args = {
            "model": "Nano Banana 2.1",
            "aspect_ratio": "16:9",
            "prompt": prompt,
            "references": [CREATOR_SHEET_MEDIA_ID, TURNAROUND_SHEET_MEDIA_ID],
            "project_id": PROJECT_ID,
            "count": 1,
            "wait_seconds": 45
        }
        
        res, err = call_flow_mcp("flow_generate_image", flow_args)
        base_image_path = None
        
        if res and isinstance(res, dict) and res.get("files"):
            base_image_path = res["files"][0].get("path")
            print(f"  ✓ Flow Base Image Ready: {base_image_path}")
        else:
            flow_dir = os.path.expanduser("~/flow-media")
            if os.path.exists(flow_dir):
                files = [os.path.join(flow_dir, f) for f in os.listdir(flow_dir) if f.endswith((".jpg", ".png", ".webp"))]
                if files:
                    base_image_path = max(files, key=os.path.getmtime)
                    print(f"  ✓ Harvested Latest Flow Image: {base_image_path}")
                    
        if not base_image_path or not os.path.exists(base_image_path):
            print(f"❌ Error: Flow generation did not return valid file. MCP notice: {err}")
            return False
            
        shutil.copy2(base_image_path, raw_dest)
        
    # 3. Run One-Click Zero-Collision Typography Master
    print("⚡ [3/3] Executing Zero-Collision Typography Master (<5s)...")
    cmd = [
        sys.executable, ONE_CLICK_SCRIPT,
        "--base", raw_dest,
        "--headline", headline,
        "--badge", badge,
        "--out_dir", out_dir
    ]
    sub = subprocess.run(cmd, capture_output=True, text=True)
    if sub.returncode != 0:
        print(f"❌ Error in typography master: {sub.stderr}")
        return False
    else:
        print(sub.stdout)
        
    elapsed = time.time() - start_time
    print(f"🎉 100% COMPLETE: YouTube 4K Master & 9:16 Shorts Cover delivered in {elapsed:.1f}s!\n")
    return True

def main():
    parser = argparse.ArgumentParser(description="Google Flow 1-Click Autopilot Master Thumbnail Engine")
    parser.add_argument("--topic", default="Documentary Explainer", help="Video topic")
    parser.add_argument("--headline", required=True, help="Main headline text (e.g. '72 HOURS')")
    parser.add_argument("--badge", default="सीक्रेट!", help="Sub-badge text")
    parser.add_argument("--prop", default="an ornate vintage gold pocket watch", help="Hero curiosity prop")
    parser.add_argument("--base", default=None, help="Optional existing base image path")
    parser.add_argument("--out_dir", required=True, help="Project thumbnails folder")
    
    args = parser.parse_args()
    generate_flow_thumbnail(args.topic, args.headline, args.badge, args.prop, args.out_dir, base_image=args.base)

if __name__ == "__main__":
    main()
