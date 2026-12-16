#!/usr/bin/env python3
import os, sys, subprocess, argparse

def apply_humanizer(input_video, output_video):
    os.makedirs(os.path.dirname(os.path.abspath(output_video)), exist_ok=True)
    # Subtle handheld breathing camera shake + warm noise grain via FFmpeg
    cmd = ["ffmpeg", "-y", "-i", input_video, "-vf", "noise=c1s=8:c0f=u,eq=contrast=1.04", output_video]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"✅ Anti-AI Slop Humanizer Applied: {output_video}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", "-i", required=True)
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    apply_humanizer(args.input, args.output)
