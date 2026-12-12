#!/usr/bin/env python3
"""
scripts/render_scale_comparison.py — Kurzgesagt Exponential Scale Comparison Engine
Part of Satyanarayan Studio: kurzgesagt-scale-comparer

Procedurally renders 1080p MP4 exponential zoom comparisons (e.g. 1 Note -> Stack -> Pallet -> Mountain)
with real-time animated multiplier HUD and scale grid lines.
"""

import os
import sys
import math
import subprocess
import argparse
from PIL import Image, ImageDraw

WIDTH = 1920
HEIGHT = 1080
FPS = 24

def start_ffmpeg_pipe(output_mp4):
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        output_mp4
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)

def render_scale_zoom(output_mp4, duration=3.0, base_unit="₹500 Note", max_multiplier=1000000):
    total_frames = int(duration * FPS)
    proc = start_ffmpeg_pipe(output_mp4)
    
    cx, cy = WIDTH // 2, HEIGHT // 2
    
    for f in range(total_frames):
        img = Image.new("RGB", (WIDTH, HEIGHT), (15, 16, 20))
        draw = ImageDraw.Draw(img)
        
        progress = f / max(total_frames - 1, 1)
        # Exponential curve: 1.0 -> max_multiplier
        exp_scale = 10.0 ** (progress * math.log10(max_multiplier))
        
        # Grid lines moving inward
        grid_spacing = 80
        offset = int((progress * 120) % grid_spacing)
        for gx in range(0, WIDTH, grid_spacing):
            draw.line([(gx + offset, 0), (gx + offset, HEIGHT)], fill=(28, 30, 36))
        for gy in range(0, HEIGHT, grid_spacing):
            draw.line([(0, gy + offset), (WIDTH, gy + offset)], fill=(28, 30, 36))
            
        # Draw central scaling object / grid cluster
        # As exp_scale grows, central object shrinks, and surrounding matrix multiplies
        rect_w = max(4, int(420 / (exp_scale ** 0.45)))
        rect_h = max(3, int(220 / (exp_scale ** 0.45)))
        
        draw.rectangle([cx - rect_w // 2, cy - rect_h // 2, cx + rect_w // 2, cy + rect_h // 2],
                       fill=(255, 220, 0), outline=(255, 255, 255), width=2)
        
        # HUD Scale Multiplier Bar
        draw.rounded_rectangle([60, 60, 580, 180], radius=16, fill=(22, 25, 32), outline=(0, 220, 255), width=3)
        draw.text((90, 80), f"SCALE: {int(exp_scale):,}x", fill=(0, 240, 255))
        
        # Stage Label
        stage_label = f"1 Unit ({base_unit})" if exp_scale < 100 else \
                      "1 Stack (₹1 Lakh)" if exp_scale < 10000 else \
                      "1 Bank Pallet (₹1 Crore)" if exp_scale < 500000 else "The Reserve Vault (₹10,000 Cr)"
        draw.text((90, 125), stage_label, fill=(255, 255, 255))
        
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"✅ Scale Comparison Rendered: {output_mp4} ({os.path.getsize(output_mp4) / 1024:.1f} KB)")
    return True

def main():
    parser = argparse.ArgumentParser(description="Kurzgesagt Exponential Scale Comparison Engine")
    parser.add_argument("--output", "-o", required=True, help="Output MP4 path")
    parser.add_argument("--duration", "-d", type=float, default=2.5, help="Duration in seconds")
    parser.add_argument("--unit", default="₹500 Note", help="Base unit name")
    args = parser.parse_args()
    
    render_scale_zoom(args.output, duration=args.duration, base_unit=args.unit)

if __name__ == "__main__":
    main()
