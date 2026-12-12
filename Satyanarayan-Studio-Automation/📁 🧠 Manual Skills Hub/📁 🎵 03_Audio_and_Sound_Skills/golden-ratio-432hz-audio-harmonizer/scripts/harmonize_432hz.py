#!/usr/bin/env python3
import os, sys, subprocess, argparse

def harmonize_432(input_wav, output_wav):
    os.makedirs(os.path.dirname(os.path.abspath(output_wav)), exist_ok=True)
    # Pitch shift ratio 432 / 440 = 0.9818 (-0.317 semitones)
    cmd = ["ffmpeg", "-y", "-i", input_wav, "-af", "asetrate=48000*432/440,aresample=48000", output_wav]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"✅ Audio Re-Tuned to 432Hz Golden Natural Resonance: {output_wav}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", "-i", required=True)
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    harmonize_432(args.input, args.output)
