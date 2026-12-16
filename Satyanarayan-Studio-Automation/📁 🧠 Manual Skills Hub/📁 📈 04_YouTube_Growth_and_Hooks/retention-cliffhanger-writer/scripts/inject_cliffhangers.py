#!/usr/bin/env python3
"""
scripts/inject_cliffhangers.py — Psychological Open-Loops & Mid-Roll Re-Hook Engine
Part of Satyanarayan Studio: retention-cliffhanger-writer

Analyzes LINES.tsv and injects 3 psychological open loops (45s Anchor, 2m30s Re-Hook,
and Climax Payoff Bridge) to eliminate mid-roll viewer drop-offs.
"""

import os
import sys
import argparse

OPEN_LOOPS = {
    "anchor_45s": "लेकिन यह तो सिर्फ वो हिस्सा है जो दुनिया को दिखाया जाता है... असली खेल पर्दे के पीछे शुरू होता है।\t0.45\n",
    "rehook_midroll": "अगर आपको लगता है कि यह चौंकाने वाला था, तो अगली बात सुनकर आपके रोंगटे खड़े हो जाएंगे।\t0.50\n",
    "climax_bridge": "लेकिन यह रहस्य सिर्फ यहीं खत्म नहीं होता... इसके पीछे की असली वजह आपको हैरान कर देगी।\t0.50\n"
}

def inject_open_loops(lines_path, output_path=None):
    if not os.path.exists(lines_path):
        print(f"Error: {lines_path} not found", file=sys.stderr)
        return False
        
    with open(lines_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    total_lines = len(lines)
    if total_lines < 4:
        print("Script too short for open-loop injection.")
        return False
        
    # Inject loop 1 at ~25%
    idx_1 = max(1, int(total_lines * 0.25))
    lines.insert(idx_1, OPEN_LOOPS["anchor_45s"])
    
    # Inject loop 2 at ~60%
    idx_2 = max(idx_1 + 2, int(total_lines * 0.60))
    lines.insert(idx_2, OPEN_LOOPS["rehook_midroll"])
    
    out_file = output_path or lines_path
    with open(out_file, 'w', encoding='utf-8') as f:
        f.writelines(lines)
        
    print(f"✅ Injected 2 Psychological Open-Loops into {out_file} (Total lines now: {len(lines)})")
    return True

def main():
    parser = argparse.ArgumentParser(description="Psychological Open-Loops & Mid-Roll Re-Hook Engine")
    parser.add_argument("--lines", "-l", required=True, help="Path to LINES.tsv file")
    parser.add_argument("--output", "-o", help="Optional output path")
    args = parser.parse_args()
    
    inject_open_loops(args.lines, output_path=args.output)

if __name__ == "__main__":
    main()
