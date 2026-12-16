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

def render_polygraph(output_mp4, duration=2.0):
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    fps, w, h = 24, 1920, 1080
    total_frames = int(duration * fps)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{w}x{h}",
           "-pix_fmt", "rgb24", "-r", str(fps), "-i", "-", "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", output_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    for f in range(total_frames):
        img = Image.new("RGB", (w, h), (10, 14, 12))
        draw = ImageDraw.Draw(img)
        progress = f / max(total_frames - 1, 1)
        is_spike = 0.45 < progress < 0.85
        col = (255, 30, 30) if is_spike else (0, 255, 120)
        
        pts = []
        for x in range(0, w, 20):
            amp = 140 if is_spike else 30
            y = int(h // 2 + amp * math.sin(x * 0.08 + f * 0.6))
            pts.append((x, y))
        draw.line(pts, fill=col, width=5)
        
        if is_spike:
            draw.rounded_rectangle([w // 2 - 280, 120, w // 2 + 280, 220], radius=14, fill=(180, 15, 20))
            draw.text((w // 2 - 180, 150), "[DECEPTION DETECTED]", fill=(255, 255, 255))
            
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    proc.wait()
    print(f"✅ Polygraph Lie Detector Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    render_polygraph(args.output)
