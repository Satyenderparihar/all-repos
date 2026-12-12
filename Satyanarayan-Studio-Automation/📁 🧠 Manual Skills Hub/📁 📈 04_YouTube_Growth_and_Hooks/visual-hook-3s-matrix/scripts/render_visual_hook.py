#!/usr/bin/env python3
"""
scripts/render_visual_hook.py — 3-Second Explosive Visual Hook Opener Engine
Part of Satyanarayan Studio: visual-hook-3s-matrix

Procedurally renders 1080p MP4 high-retention 0-3s hook openers:
climax_flash, wax_seal_breach, stopwatch_countdown, inverted_reality, evidence_slam.
"""

import os
import sys
import math
import subprocess
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# --- UNIVERSAL HINDI / DEVANAGARI FONT RESOLVER ---
import os
from PIL import ImageFont

def get_hud_font(size=36, text=""):
    is_hindi = any('\u0900' <= ch <= '\u097f' for ch in str(text or ""))
    candidates = []
    if is_hindi:
        candidates = [
            "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-ExtraBold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-Bold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/Khand-Bold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/NotoSansDevanagari-VF.ttf",
            "/data/user/0/com.termux/files/home/.gemini/config/skills/viral-thumbnail-master/scripts/fonts/mukta_Mukta-ExtraBold.ttf"
        ]
    else:
        candidates = [
            "/data/user/0/com.termux/files/home/.fonts/english/Anton-Regular.ttf",
            "/data/user/0/com.termux/files/home/.fonts/english/LiberationSans-Bold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-ExtraBold.ttf"
        ]
    for c in candidates:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except Exception:
                pass
    return ImageFont.load_default()

WIDTH = 1920
HEIGHT = 1080
FPS = 24

def start_ffmpeg_pipe(output_mp4, w=WIDTH, h=HEIGHT, fps=FPS):
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{w}x{h}",
        "-pix_fmt", "rgb24",
        "-r", str(fps),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        output_mp4
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)

def render_wax_seal_breach(output_path, duration=1.5):
    """Renders classified dossier red wax seal breaking open."""
    total_frames = int(duration * FPS)
    proc = start_ffmpeg_pipe(output_path)
    
    crack_frame = int(0.6 * FPS)
    
    for f in range(total_frames):
        img = Image.new("RGB", (WIDTH, HEIGHT), (22, 20, 18))
        draw = ImageDraw.Draw(img)
        
        # Kraft folder surface
        draw.rectangle([WIDTH // 2 - 450, HEIGHT // 2 - 320, WIDTH // 2 + 450, HEIGHT // 2 + 320],
                       fill=(140, 110, 75), outline=(90, 70, 45), width=8)
        
        # Red string across folder
        draw.line([(WIDTH // 2 - 450, HEIGHT // 2), (WIDTH // 2 + 450, HEIGHT // 2)], fill=(180, 20, 20), width=6)
        
        cx, cy = WIDTH // 2, HEIGHT // 2
        seal_r = 110
        
        if f < crack_frame:
            # Intact glowing crimson wax seal
            draw.ellipse([cx - seal_r, cy - seal_r, cx + seal_r, cy + seal_r], fill=(180, 15, 25), outline=(220, 40, 50), width=6)
            draw.text((cx - 80, cy - 18), "CLASSIFIED", fill=(255, 230, 230))
        else:
            # Seal cracks and splits apart
            t = (f - crack_frame) / max(total_frames - crack_frame, 1)
            spread = int(120 * (t ** 1.5))
            # Left shard
            draw.pieslice([cx - seal_r - spread, cy - seal_r, cx + seal_r - spread, cy + seal_r], 90, 270, fill=(170, 15, 25))
            # Right shard
            draw.pieslice([cx - seal_r + spread, cy - seal_r, cx + seal_r + spread, cy + seal_r], 270, 90, fill=(170, 15, 25))
            # White explosive dust motes
            draw.ellipse([cx - 20 - spread, cy - 10, cx + 20 + spread, cy + 10], outline=(255, 255, 255), width=3)
            
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()

def render_stopwatch_countdown(output_path, duration=2.0):
    """Renders vintage stopwatch ticking down 03 -> 02 -> 01 -> 00."""
    total_frames = int(duration * FPS)
    proc = start_ffmpeg_pipe(output_path)
    
    for f in range(total_frames):
        img = Image.new("RGB", (WIDTH, HEIGHT), (14, 15, 18))
        draw = ImageDraw.Draw(img)
        
        cx, cy = WIDTH // 2, HEIGHT // 2
        rad = 240
        # Dial circle
        draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=(24, 25, 28), outline=(255, 200, 50), width=8)
        
        # Ticking needle
        progress = f / max(total_frames - 1, 1)
        angle = math.radians(-90 + progress * 360)
        nx = int(cx + (rad - 30) * math.cos(angle))
        ny = int(cy + (rad - 30) * math.sin(angle))
        draw.line([(cx, cy), (nx, ny)], fill=(255, 50, 50), width=6)
        draw.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=(255, 255, 255))
        
        # Big countdown number
        sec_left = max(0, 3 - int(progress * 3.5))
        num_str = f"0{sec_left}"
        draw.text((cx - 40, cy + 80), num_str, fill=(255, 255, 255))
        
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()

def main():
    parser = argparse.ArgumentParser(description="3-Second Explosive Visual Hook Opener Engine")
    parser.add_argument("--preset", "-p", choices=["wax_seal_breach", "stopwatch_countdown"],
                        default="wax_seal_breach", help="Visual hook opener preset")
    parser.add_argument("--output", "-o", required=True, help="Path to output MP4 file")
    parser.add_argument("--duration", "-d", type=float, default=1.5, help="Duration in seconds")
    args = parser.parse_args()
    
    print(f"\n[Visual-Hook] Rendering '{args.preset}' ({args.duration}s) to {args.output}...")
    if args.preset == "wax_seal_breach":
        render_wax_seal_breach(args.output, duration=args.duration)
    elif args.preset == "stopwatch_countdown":
        render_stopwatch_countdown(args.output, duration=args.duration)
    print(f"✅ Hook Opener Ready: {args.output} ({os.path.getsize(args.output) / 1024:.1f} KB)\n")

if __name__ == "__main__":
    main()
