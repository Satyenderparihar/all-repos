#!/usr/bin/env python3
import subprocess, argparse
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

def render_illusion(output_mp4, duration=2.5, fps=30):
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
        t = i / total_frames
        img = Image.new("RGB", (w, h), (20, 22, 28))
        d = ImageDraw.Draw(img)
        
        d.text((w//2, 180), "WHICH LINE IS LONGER?", fill=(255, 255, 255), anchor="mm")
        
        # Line A (Arrowheads outward)
        d.line([(600, 420), (1320, 420)], fill=(255, 255, 255), width=8)
        d.line([(600, 420), (660, 360)], fill=(255, 255, 255), width=8)
        d.line([(600, 420), (660, 480)], fill=(255, 255, 255), width=8)
        d.line([(1320, 420), (1260, 360)], fill=(255, 255, 255), width=8)
        d.line([(1320, 420), (1260, 480)], fill=(255, 255, 255), width=8)
        
        # Line B (Arrowheads inward)
        d.line([(600, 680), (1320, 680)], fill=(255, 255, 255), width=8)
        d.line([(600, 680), (540, 620)], fill=(255, 255, 255), width=8)
        d.line([(600, 680), (540, 740)], fill=(255, 255, 255), width=8)
        d.line([(1320, 680), (1380, 620)], fill=(255, 255, 255), width=8)
        d.line([(1320, 680), (1380, 740)], fill=(255, 255, 255), width=8)
        
        if t > 0.6:
            # Measure bars reveal they are identical
            d.line([(600, 300), (600, 800)], fill=(0, 240, 255), width=3)
            d.line([(1320, 300), (1320, 800)], fill=(0, 240, 255), width=3)
            d.text((w//2, 880), "THEY ARE 100% IDENTICAL", fill=(0, 255, 200), anchor="mm")
            
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render optical illusion.")
    parser.add_argument("--output", "-o", type=str, default="illusion.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.5)
    args = parser.parse_args()
    render_illusion(args.output, args.duration)
