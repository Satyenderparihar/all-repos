#!/usr/bin/env python3
import argparse, json, sys

def optimize_script(script_text):
    banned = ["welcome back", "aaj hum baat karenge", "aaj ke video me", "subscribe", "like share", "hello dosto", "in this video"]
    lines = [l.strip() for l in script_text.splitlines() if l.strip()]
    cleaned = []
    for l in lines:
        lower = l.lower()
        if not any(b in lower for b in banned):
            cleaned.append(l)
    
    hook_template = [
        "/* 00:00 - 00:03 HOOK */ " + (cleaned[0] if cleaned else "Look at this number carefully."),
        "/* 00:03 - 00:10 STAKES */ In the next 30 seconds, you will discover the truth that 99% of people never see.",
        "/* 00:10 - 00:20 CURIOSITY LOOP */ But before that happened, one fatal mistake changed everything.",
        "/* 00:20 - 00:30 VISUAL BEAT SPIKE */ Watch closely as the evidence unfolds."
    ]
    return {
        "status": "success",
        "retained_lines_count": len(cleaned),
        "optimized_first_30s": hook_template,
        "advice": "Deploy visual cuts every 1.2s to guarantee >75% retention at 00:30."
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Optimize first 30 seconds for YouTube Studio retention curve.")
    parser.add_argument("--script", "-s", type=str, default="Welcome back dosto, aaj hum baat karenge ek bade scam ke bare me.", help="Initial draft text")
    args = parser.parse_args()
    res = optimize_script(args.script)
    print(json.dumps(res, indent=2))
