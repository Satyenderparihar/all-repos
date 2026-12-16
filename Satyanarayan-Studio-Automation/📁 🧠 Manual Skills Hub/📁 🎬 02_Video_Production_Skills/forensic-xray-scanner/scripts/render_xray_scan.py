#!/usr/bin/env python3
"""
scripts/render_xray_scan.py — Johnny Harris Holographic X-Ray & Blueprint Scanner
Part of Satyanarayan Studio: forensic-xray-scanner

Renders 1080p MP4 holographic x-ray blueprint scanner wipe over documents,
currency notes, and contracts using Pillow and FFmpeg.
"""

import os
import sys
import math
import subprocess
import argparse
from PIL import Image, ImageDraw, ImageOps, ImageFilter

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

def render_xray_scan(image_path, output_mp4, duration=2.5):
    total_frames = int(duration * FPS)
    orig = Image.open(image_path).convert("RGB").resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    
    # Inverted cyan blueprint x-ray version
    gray = ImageOps.grayscale(orig)
    inverted = ImageOps.invert(gray)
    # Tint cyan/blue
    xray = ImageOps.colorize(inverted, black=(5, 20, 45), white=(0, 240, 255))
    
    proc = start_ffmpeg_pipe(output_mp4)
    
    for f in range(total_frames):
        progress = f / max(total_frames - 1, 1)
        scan_y = int(progress * (HEIGHT + 80)) - 40
        
        # Composite frame: top part is xray, bottom is orig
        frame = orig.copy()
        if scan_y > 0:
            box = (0, 0, WIDTH, min(HEIGHT, scan_y))
            frame.paste(xray.crop(box), (0, 0))
            
        draw = ImageDraw.Draw(frame)
        
        # Draw glowing neon laser scanline
        if 0 <= scan_y <= HEIGHT:
            # Laser glow
            draw.line([(0, scan_y), (WIDTH, scan_y)], fill=(0, 255, 255), width=6)
            draw.line([(0, scan_y), (WIDTH, scan_y)], fill=(255, 255, 255), width=2)
            # HUD marker
            draw.text((40, scan_y - 25), "FORENSIC SPECTRUM ANALYSIS // ACTIVE", fill=(0, 255, 255))
            
        proc.stdin.write(frame.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"✅ X-Ray Scanner Rendered: {output_mp4} ({os.path.getsize(output_mp4) / 1024:.1f} KB)")
    return True

def main():
    parser = argparse.ArgumentParser(description="Holographic X-Ray & Blueprint Scanner")
    parser.add_argument("--image", "-i", required=True, help="Input image/document path")
    parser.add_argument("--output", "-o", required=True, help="Output MP4 path")
    parser.add_argument("--duration", "-d", type=float, default=2.0, help="Scan duration")
    args = parser.parse_args()
    
    render_xray_scan(args.image, args.output, duration=args.duration)

if __name__ == "__main__":
    main()
