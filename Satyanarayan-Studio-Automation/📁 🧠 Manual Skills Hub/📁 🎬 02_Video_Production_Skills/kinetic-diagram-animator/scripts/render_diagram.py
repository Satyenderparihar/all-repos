#!/usr/bin/env python3
"""
scripts/render_diagram.py — Veritasium & 3Blue1Brown Style Flowchart & Node Engine
Part of Satyanarayan Studio: kinetic-diagram-animator

Procedurally renders 1080p MP4 animated flowcharts, connecting nodes,
and glowing data pulses to visualize psychological and economic loops.
"""

import os
import sys
import math
import subprocess
import argparse
from PIL import Image, ImageDraw, ImageFont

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

def render_loop_diagram(nodes, output_mp4, duration=3.0):
    total_frames = int(duration * FPS)
    proc = start_ffmpeg_pipe(output_mp4)
    
    # 4 corner/circular node positions
    cx, cy = WIDTH // 2, HEIGHT // 2
    rad_x, rad_y = 480, 260
    
    node_coords = []
    n_count = len(nodes)
    for i in range(n_count):
        theta = -math.pi / 2 + (i * 2.0 * math.pi / n_count)
        nx = int(cx + rad_x * math.cos(theta))
        ny = int(cy + rad_y * math.sin(theta))
        node_coords.append((nx, ny))
        
    for f in range(total_frames):
        img = Image.new("RGB", (WIDTH, HEIGHT), (16, 17, 20))
        draw = ImageDraw.Draw(img)
        
        progress = f / max(total_frames - 1, 1)
        
        # 1. Connecting path lines
        for i in range(n_count):
            p1 = node_coords[i]
            p2 = node_coords[(i + 1) % n_count]
            draw.line([p1, p2], fill=(45, 50, 60), width=4)
            
        # 2. Glowing pulse traveling along the loop
        pulse_idx = (progress * n_count * 2.0) % n_count
        seg_idx = int(pulse_idx)
        seg_t = pulse_idx - seg_idx
        p_start = node_coords[seg_idx]
        p_end = node_coords[(seg_idx + 1) % n_count]
        pulse_x = int(p_start[0] + (p_end[0] - p_start[0]) * seg_t)
        pulse_y = int(p_start[1] + (p_end[1] - p_start[1]) * seg_t)
        
        # Glow
        draw.ellipse([pulse_x - 16, pulse_y - 16, pulse_x + 16, pulse_y + 16], fill=(0, 230, 255))
        draw.ellipse([pulse_x - 8, pulse_y - 8, pulse_x + 8, pulse_y + 8], fill=(255, 255, 255))
        
        # 3. Draw Nodes
        nw, nh = 260, 90
        for i, (nx, ny) in enumerate(node_coords):
            # Check if active
            is_active = (seg_idx == i)
            border_col = (0, 220, 255) if is_active else (255, 200, 50) if i == 0 else (70, 75, 90)
            bg_col = (25, 30, 38) if is_active else (22, 24, 28)
            
            draw.rounded_rectangle([nx - nw // 2, ny - nh // 2, nx + nw // 2, ny + nh // 2],
                                   radius=14, fill=bg_col, outline=border_col, width=3 if is_active else 2)
            
            # Text label
            label = nodes[i][:18]
            draw.text((nx - len(label) * 5, ny - 10), label, fill=(255, 255, 255))
            
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"✅ Kinetic Diagram Rendered: {output_mp4} ({os.path.getsize(output_mp4) / 1024:.1f} KB)")
    return True

def main():
    parser = argparse.ArgumentParser(description="Veritasium Kinetic Diagram Animator")
    parser.add_argument("--nodes", "-n", nargs="+", default=["TRIGGER", "CRAVING", "ACTION", "CRASH"],
                        help="List of loop node names")
    parser.add_argument("--output", "-o", required=True, help="Output MP4 path")
    parser.add_argument("--duration", "-d", type=float, default=2.5, help="Duration in seconds")
    args = parser.parse_args()
    
    render_loop_diagram(args.nodes, args.output, duration=args.duration)

if __name__ == "__main__":
    main()
