#!/usr/bin/env python3
import os, sys, subprocess, argparse

def apply_vacuum(audio_wav, output_wav, drop_sec=14.2, duration=0.4):
    os.makedirs(os.path.dirname(os.path.abspath(output_wav)), exist_ok=True)
    cmd = ["ffmpeg", "-y", "-i", audio_wav, "-af", f"volume=enable='between(t,{drop_sec},{drop_sec+duration})':volume=0", output_wav]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"✅ 0.4s Zero-Decibel Silence Void Injected at {drop_sec}s: {output_wav}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", "-i", required=True)
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    apply_vacuum(args.input, args.output)
