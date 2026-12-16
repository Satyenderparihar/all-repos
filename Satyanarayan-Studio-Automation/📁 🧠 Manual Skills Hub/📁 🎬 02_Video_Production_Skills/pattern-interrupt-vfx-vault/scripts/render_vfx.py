#!/usr/bin/env python3
"""
scripts/render_vfx.py — Vox & Dhruv Rathee Pattern Interrupt VFX Vault
Part of Satyanarayan Studio: pattern-interrupt-vfx-vault

Procedurally renders 1080p MP4 pattern interrupt animations (anamorphic letterbox snap,
CRT turn-off, RGB glitch split, red string conspiracy line, torn paper wipe).
"""

import os
import sys
import math
import subprocess
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

WIDTH = 1920
HEIGHT = 1080
FPS = 24

def render_letterbox_snap(output_path, duration=1.2, bar_height=140):
    """Renders anamorphic letterbox snap (top and bottom black bars slam in)."""
    total_frames = int(duration * FPS)
    proc = start_ffmpeg_pipe(output_path)
    
    # 0.2s slam, hold for rest of duration
    snap_frames = int(0.25 * FPS)
    
    for f in range(total_frames):
        img = Image.new("RGBA", (WIDTH, HEIGHT), (25, 25, 28, 255))
        draw = ImageDraw.Draw(img)
        
        if f < snap_frames:
            # Spring overshoot slam
            t = f / snap_frames
            ease = 1.0 - math.exp(-6.0 * t) * math.cos(math.pi * 1.5 * t)
            cur_bar = int(bar_height * ease)
        else:
            cur_bar = bar_height
            
        # Draw letterbox bars
        draw.rectangle([0, 0, WIDTH, cur_bar], fill=(0, 0, 0, 255))
        draw.rectangle([0, HEIGHT - cur_bar, WIDTH, HEIGHT], fill=(0, 0, 0, 255))
        
        proc.stdin.write(img.convert("RGB").tobytes())
        
    proc.stdin.close()
    proc.wait()

def render_crt_turnoff(output_path, duration=0.8):
    """Renders vintage CRT television turn-off collapse effect."""
    total_frames = int(duration * FPS)
    proc = start_ffmpeg_pipe(output_path)
    
    for f in range(total_frames):
        t = f / max(total_frames - 1, 1)
        img = Image.new("RGB", (WIDTH, HEIGHT), (0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Phase 1 (0.0 - 0.45): Screen collapses vertically to a thin horizontal slit
        if t < 0.45:
            slit_h = max(3, int(HEIGHT * (1.0 - (t / 0.45) ** 1.8)))
            slit_y = (HEIGHT - slit_h) // 2
            # Bright phosphor white with blue fringing
            draw.rectangle([0, slit_y, WIDTH, slit_y + slit_h], fill=(220, 240, 255))
            draw.rectangle([0, slit_y + slit_h // 2, WIDTH, slit_y + slit_h // 2 + 1], fill=(255, 255, 255))
        # Phase 2 (0.45 - 0.75): Slit collapses horizontally into a single blinding point
        elif t < 0.75:
            t2 = (t - 0.45) / 0.30
            dot_w = max(4, int(WIDTH * (1.0 - t2 ** 2.0)))
            cx = WIDTH // 2
            cy = HEIGHT // 2
            draw.rectangle([cx - dot_w // 2, cy - 2, cx + dot_w // 2, cy + 2], fill=(255, 255, 255))
        # Phase 3 (0.75 - 1.0): Phosphor fade to pitch black
        else:
            t3 = (t - 0.75) / 0.25
            alpha = max(0, int(255 * (1.0 - t3)))
            cx = WIDTH // 2
            cy = HEIGHT // 2
            draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(alpha, alpha, alpha))
            
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()

def render_rgb_glitch(output_path, duration=1.0):
    """Renders dynamic RGB chromatic aberration glitch split with horizontal distortion bands."""
    total_frames = int(duration * FPS)
    proc = start_ffmpeg_pipe(output_path)
    
    for f in range(total_frames):
        t = f / max(total_frames - 1, 1)
        # Glitch pulses at peak intervals
        is_glitch = (0.2 < t < 0.5) or (0.7 < t < 0.85)
        
        img = Image.new("RGB", (WIDTH, HEIGHT), (20, 20, 22))
        draw = ImageDraw.Draw(img)
        
        if is_glitch:
            shift = int(24 * math.sin(f * 1.8))
            # Draw red and cyan split graphic elements
            cx, cy = WIDTH // 2, HEIGHT // 2
            # Red channel
            draw.rectangle([cx - 280 + shift, cy - 100, cx + 280 + shift, cy + 100], fill=(255, 0, 50))
            # Cyan channel
            draw.rectangle([cx - 280 - shift, cy - 100, cx + 280 - shift, cy + 100], fill=(0, 220, 255))
            # Center blend
            draw.rectangle([cx - 270, cy - 90, cx + 270, cy + 90], fill=(255, 255, 255))
            
            # Horizontal scanline tear bars
            for bar_y in range(cy - 120, cy + 120, 16):
                draw.line([(0, bar_y), (WIDTH, bar_y)], fill=(0, 0, 0), width=4)
        else:
            # Clean hold
            cx, cy = WIDTH // 2, HEIGHT // 2
            draw.rectangle([cx - 280, cy - 100, cx + 280, cy + 100], fill=(240, 240, 240))
            
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()

def render_red_string(output_path, duration=1.2):
    """Renders procedural red yarn conspiracy string snapping between two pins."""
    total_frames = int(duration * FPS)
    proc = start_ffmpeg_pipe(output_path)
    
    p1 = (int(WIDTH * 0.28), int(HEIGHT * 0.38))
    p2 = (int(WIDTH * 0.72), int(HEIGHT * 0.62))
    
    snap_frames = int(0.35 * FPS)
    
    for f in range(total_frames):
        img = Image.new("RGB", (WIDTH, HEIGHT), (24, 22, 20))
        draw = ImageDraw.Draw(img)
        
        # Draw wooden pinboard pins
        draw.ellipse([p1[0] - 14, p1[1] - 14, p1[0] + 14, p1[1] + 14], fill=(255, 40, 40), outline=(255, 255, 255), width=3)
        draw.ellipse([p2[0] - 14, p2[1] - 14, p2[0] + 14, p2[1] + 14], fill=(255, 40, 40), outline=(255, 255, 255), width=3)
        
        # String progress
        t = min(1.0, f / snap_frames)
        ease = 1.0 - math.exp(-7.0 * t) * math.cos(math.pi * 2.0 * t)
        
        cur_x = int(p1[0] + (p2[0] - p1[0]) * ease)
        cur_y = int(p1[1] + (p2[1] - p1[1]) * ease)
        
        # Shadow of string
        draw.line([p1, (cur_x, cur_y + 12)], fill=(0, 0, 0), width=6)
        # Rich crimson yarn string
        draw.line([p1, (cur_x, cur_y)], fill=(225, 20, 20), width=5)
        draw.line([p1, (cur_x, cur_y)], fill=(255, 80, 80), width=2)
        
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()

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

def main():
    parser = argparse.ArgumentParser(description="Pattern Interrupt VFX Vault")
    parser.add_argument("--preset", "-p", choices=["letterbox_snap", "crt_off", "rgb_glitch", "red_string"],
                        default="letterbox_snap", help="VFX pattern interrupt preset")
    parser.add_argument("--output", "-o", required=True, help="Path to output MP4 file")
    parser.add_argument("--duration", "-d", type=float, default=1.0, help="Duration in seconds")
    args = parser.parse_args()
    
    print(f"\n[VFX Vault] Rendering '{args.preset}' ({args.duration}s) to {args.output}...")
    
    if args.preset == "letterbox_snap":
        render_letterbox_snap(args.output, duration=args.duration)
    elif args.preset == "crt_off":
        render_crt_turnoff(args.output, duration=args.duration)
    elif args.preset == "rgb_glitch":
        render_rgb_glitch(args.output, duration=args.duration)
    elif args.preset == "red_string":
        render_red_string(args.output, duration=args.duration)
        
    print(f"✅ Pattern Interrupt Rendered: {args.output} ({os.path.getsize(args.output) / 1024:.1f} KB)\n")

if __name__ == "__main__":
    main()
