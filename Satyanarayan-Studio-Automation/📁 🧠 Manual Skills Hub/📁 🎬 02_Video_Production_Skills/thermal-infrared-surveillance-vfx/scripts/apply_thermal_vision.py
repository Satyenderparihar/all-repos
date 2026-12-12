#!/usr/bin/env python3
import os, sys, subprocess, argparse

def apply_thermal(input_path, output_path):
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    cmd = ["ffmpeg", "-y", "-i", input_path, "-vf", "curves=color_negative,colorbalance=rs=0.25:bs=-0.15", output_path]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"✅ Thermal FLIR Heat-Vision Applied: {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", "-i", required=True)
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    apply_thermal(args.input, args.output)
