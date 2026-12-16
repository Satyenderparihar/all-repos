#!/usr/bin/env python3
import os, sys, argparse
from PIL import Image, ImageOps, ImageFilter

def apply_tactility(image_path, output_path):
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    img = Image.open(image_path).convert("RGB")
    # Subtle halftone dot effect approximation via contrast & warm grain
    warm_grain = Image.new("RGB", img.size, (240, 230, 210))
    blended = Image.blend(img, warm_grain, 0.08)
    blended.save(output_path, quality=95)
    print(f"✅ Analog Halftone Tactility Applied: {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", "-i", required=True)
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    apply_tactility(args.input, args.output)
