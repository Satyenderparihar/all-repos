#!/usr/bin/env python3
import os, sys, argparse
from PIL import Image, ImageEnhance

def generate_variants(master_img_path):
    if not os.path.exists(master_img_path):
        print(f"Master image not found: {master_img_path}")
        return
        
    base = Image.open(master_img_path).convert("RGB")
    dir_name = os.path.dirname(master_img_path) or "."
    
    # Variant 1: Electric Amber (Warm boost)
    r, g, b = base.split()
    r_boost = r.point(lambda p: min(255, int(p * 1.25)))
    amber = Image.merge("RGB", (r_boost, g, b))
    amber.save(os.path.join(dir_name, "thumbnail_amber.jpg"), quality=95)
    
    # Variant 2: Neon Cyan (Cold tech mystery)
    b_boost = b.point(lambda p: min(255, int(p * 1.3)))
    cyan = Image.merge("RGB", (r, g, b_boost))
    cyan.save(os.path.join(dir_name, "thumbnail_cyan.jpg"), quality=95)
    
    # Variant 3: Blood Crimson (Emergency danger)
    r_high = r.point(lambda p: min(255, int(p * 1.4)))
    b_low = b.point(lambda p: int(p * 0.7))
    crimson = Image.merge("RGB", (r_high, g, b_low))
    crimson.save(os.path.join(dir_name, "thumbnail_crimson.jpg"), quality=95)
    
    print("Generated 3 psychological variants: thumbnail_amber.jpg, thumbnail_cyan.jpg, thumbnail_crimson.jpg")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate 3 YouTube Studio Test & Compare thumbnail variants.")
    parser.add_argument("--input", "-i", type=str, required=True)
    args = parser.parse_args()
    generate_variants(args.input)
