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

def render_shockwave(output_mp4, duration=1.5, fps=30):
    w, h = 1080, 1920 # Vertical 9:16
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
        img = Image.new("RGB", (w, h), (10, 10, 15))
        d = ImageDraw.Draw(img)
        # Expanding shockwave rings
        radius = int(t * 1200)
        alpha = int((1 - t) * 255)
        d.ellipse([(w//2 - radius, h//2 - radius), (w//2 + radius, h//2 + radius)], outline=(255, 30, 60), width=18)
        d.ellipse([(w//2 - radius//2, h//2 - radius//2), (w//2 + radius//2, h//2 + radius//2)], outline=(0, 240, 255), width=8)
        d.text((w//2, h//2), "STOP SCROLLING", fill=(255, 255, 255), anchor="mm")
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render 9:16 scroll stopper.")
    parser.add_argument("--output", "-o", type=str, default="shorts_freeze.mp4")
    parser.add_argument("--duration", "-d", type=float, default=1.2)
    args = parser.parse_args()
    render_shockwave(args.output, args.duration)
