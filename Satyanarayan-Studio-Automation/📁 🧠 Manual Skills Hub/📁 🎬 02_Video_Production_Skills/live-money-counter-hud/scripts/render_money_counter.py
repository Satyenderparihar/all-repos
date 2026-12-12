#!/usr/bin/env python3
import os, sys, math, subprocess, argparse
from PIL import Image, ImageDraw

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

def render_counter(output_mp4, duration=2.5, start_val=0, end_val=500000):
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    fps, w, h = 24, 1920, 1080
    total_frames = int(duration * fps)
    
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{w}x{h}",
           "-pix_fmt", "rgb24", "-r", str(fps), "-i", "-", "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", output_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    for f in range(total_frames):
        img = Image.new("RGB", (w, h), (18, 18, 22))
        draw = ImageDraw.Draw(img)
        progress = (f / max(total_frames - 1, 1)) ** 1.3
        cur_val = int(start_val + (end_val - start_val) * progress)
        
        # HUD Card
        draw.rounded_rectangle([1350, 60, 1860, 180], radius=16, fill=(24, 25, 30), outline=(255, 50, 50), width=4)
        draw.text((1380, 80), "LIVE CASH LOSS RATE", fill=(255, 100, 100))
        draw.text((1380, 120), f"-₹{cur_val:,}", fill=(255, 40, 40))
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"✅ Live Money Counter Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    parser.add_argument("--duration", "-d", type=float, default=2.0)
    args = parser.parse_args()
    render_counter(args.output, args.duration)
