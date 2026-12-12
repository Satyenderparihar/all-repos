#!/usr/bin/env python3
"""
scripts/apply_color_grade.py — Psychological Emotion & Mood Color Grader
Part of Satyanarayan Studio: subconscious-color-grader

Applies cinematic psychological color grading presets (dark_psychology, scam_alert,
golden_truth, vintage_paper) using FFmpeg video and image filters.
"""

import os
import sys
import subprocess
import argparse

PRESETS = {
    "dark_psychology": "eq=contrast=1.22:brightness=-0.03:saturation=0.82,colorbalance=rs=-0.08:gs=0.03:bs=0.10",
    "scam_alert": "eq=contrast=1.28:saturation=1.1,colorbalance=rs=0.16:rm=0.10:bs=-0.08,vignette=angle=0.45",
    "golden_truth": "eq=contrast=1.12:saturation=1.05,colorbalance=rs=0.10:gs=0.05:bs=-0.08",
    "vintage_paper": "eq=contrast=1.15:saturation=0.72,colorbalance=rs=0.08:gs=0.06:bs=-0.04"
}

def apply_grade(input_path, output_path, preset="dark_psychology"):
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    vf = PRESETS.get(preset, PRESETS["dark_psychology"])
    
    cmd = [
        "ffmpeg", "-y",
        "-i", input_path,
        "-vf", vf,
        "-c:a", "copy",
        output_path
    ]
    
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"✅ Psychological Color Grade '{preset}' Applied: {output_path}")
    return True

def main():
    parser = argparse.ArgumentParser(description="Psychological Emotion & Mood Color Grader")
    parser.add_argument("--input", "-i", required=True, help="Input video or image")
    parser.add_argument("--output", "-o", required=True, help="Output graded file")
    parser.add_argument("--preset", "-p", choices=list(PRESETS.keys()), default="dark_psychology",
                        help="Psychological grade preset")
    args = parser.parse_args()
    
    apply_grade(args.input, args.output, preset=args.preset)

if __name__ == "__main__":
    main()
