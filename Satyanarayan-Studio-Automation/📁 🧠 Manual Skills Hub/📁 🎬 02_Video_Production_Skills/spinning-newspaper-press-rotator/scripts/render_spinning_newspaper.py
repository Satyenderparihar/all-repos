#!/usr/bin/env python3
import os, sys, math, subprocess, argparse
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

def render_newspaper(output_mp4, headline, duration_sec=2.0, fps=30):
    w, h = 1920, 1080
    total_frames = int(duration_sec * fps)
    
    # Base newspaper texture (paper canvas)
    news_w, news_h = 1200, 800
    base = Image.new("RGB", (news_w, news_h), (240, 235, 220))
    d = ImageDraw.Draw(base)
    
    # Newspaper Header
    d.rectangle([(20, 20), (news_w-20, 100)], fill=(30, 30, 30))
    d.text((news_w//2, 60), "DAILY GLOBAL CHRONICLE", fill=(255, 255, 255), font=get_hud_font(32, "DAILY"), anchor="mm")
    d.line([(20, 110), (news_w-20, 110)], fill=(50, 50, 50), width=4)
    d.line([(20, 116), (news_w-20, 116)], fill=(50, 50, 50), width=1)
    
    # Headline text
    d.text((news_w//2, 220), headline, fill=(15, 15, 15), font=get_hud_font(68, headline), anchor="mm")
    d.line([(40, 300), (news_w-40, 300)], fill=(100, 100, 100), width=2)
    
    # Mock text columns
    for col in range(3):
        col_x = 40 + col * 380
        for row in range(12):
            d.line([(col_x, 330 + row * 30), (col_x + 340, 330 + row * 30)], fill=(120, 115, 100), width=6)
            
    # Pipe to ffmpeg
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{w}x{h}", "-pix_fmt", "rgb24", "-r", str(fps),
        "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
        output_mp4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    
    for i in range(total_frames):
        t = i / total_frames
        # Zoom from 0.05 to 1.0, rotate from 720 deg to 0 deg
        zoom = 0.05 + 0.95 * (1 - (1 - t)**3)
        angle = 720.0 * (1 - t)**2
        
        cur_w = max(10, int(news_w * zoom))
        cur_h = max(10, int(news_h * zoom))
        resized = base.resize((cur_w, cur_h), Image.Resampling.BILINEAR)
        rotated = resized.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
        
        frame = Image.new("RGB", (w, h), (15, 15, 20))
        rx, ry = (w - rotated.width) // 2, (h - rotated.height) // 2
        frame.paste(rotated, (rx, ry))
        proc.stdin.write(frame.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render 3D spinning newspaper headline MP4.")
    parser.add_argument("--output", "-o", type=str, default="newspaper_spin.mp4")
    parser.add_argument("--headline", "-H", type=str, default="MARKET CRASHES: BILLIONS LOST")
    parser.add_argument("--duration", "-d", type=float, default=1.8)
    args = parser.parse_args()
    render_newspaper(args.output, args.headline, args.duration)
