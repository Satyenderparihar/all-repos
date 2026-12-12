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

def render_crash(output_mp4, duration=2.5, fps=30):
    w, h = 1920, 1080
    total_frames = int(duration * fps)
    
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{w}x{h}", "-pix_fmt", "rgb24", "-r", str(fps),
        "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
        output_mp4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    
    candlesticks = []
    curr_y = 250
    for idx in range(30):
        curr_y += random.randint(10, 35) # cascading downwards
        candlesticks.append(curr_y)
        
    for i in range(total_frames):
        t = i / total_frames
        visible_count = int(t * len(candlesticks))
        
        img = Image.new("RGB", (w, h), (18, 15, 20))
        d = ImageDraw.Draw(img)
        
        # Grid lines
        for y in range(200, 900, 100):
            d.line([(100, y), (1820, y)], fill=(35, 30, 40), width=1)
            
        # Draw candlesticks
        for c_idx in range(visible_count):
            cx = 150 + c_idx * 55
            cy = candlesticks[c_idx]
            d.line([(cx, cy - 25), (cx, cy + 55)], fill=(255, 40, 60), width=3)
            d.rectangle([(cx - 16, cy), (cx + 16, cy + 38)], fill=(220, 20, 50))
            
        # Live Ticker HUD
        loss_pct = int(t * 84)
        d.text((150, 120), f"NASDAQ: -{loss_pct}% [CRITICAL CRASH]", fill=(255, 50, 60), anchor="lm")
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render market crash candlesticks.")
    parser.add_argument("--output", "-o", type=str, default="market_crash.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.5)
    args = parser.parse_args()
    render_crash(args.output, args.duration)
