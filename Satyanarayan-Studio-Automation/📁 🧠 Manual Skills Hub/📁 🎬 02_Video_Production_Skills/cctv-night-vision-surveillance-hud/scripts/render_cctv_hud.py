#!/usr/bin/env python3
import subprocess, argparse, random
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

def render_cctv(output_mp4, duration=2.0, fps=30):
    w, h = 1920, 1080
    total_frames = int(duration * fps)
    
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{w}x{h}", "-pix_fmt", "rgb24", "-r", str(fps),
        "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
        output_mp4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    
    for i in range(total_frames):
        # Night vision greenish monochrome
        img = Image.new("RGB", (w, h), (15, 35, 20))
        d = ImageDraw.Draw(img)
        
        # Scanlines
        for y in range(0, h, 6):
            d.line([(0, y), (w, y)], fill=(10, 25, 15), width=1)
            
        # HUD Text & Blinking REC
        rec_visible = (i % 30) < 15
        if rec_visible:
            d.ellipse([(60, 55), (80, 75)], fill=(255, 30, 30))
            d.text((95, 65), "REC [LIVE]", fill=(240, 240, 240), anchor="lm")
            
        time_str = f"CAM-04 // 2024-03-12 02:44:{i%60:02d} UTC"
        d.text((w - 60, 65), time_str, fill=(180, 255, 180), anchor="rm")
        d.text((w//2, h - 80), "RESTRICTED SECURITY FEED - LEVEL 5 CLEARANCE", fill=(100, 200, 100), anchor="mm")
        
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render CCTV surveillance HUD.")
    parser.add_argument("--output", "-o", type=str, default="cctv_hud.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.0)
    args = parser.parse_args()
    render_cctv(args.output, args.duration)
