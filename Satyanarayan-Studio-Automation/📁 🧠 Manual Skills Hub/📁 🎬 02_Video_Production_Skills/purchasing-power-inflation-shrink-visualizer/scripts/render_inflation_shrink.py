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

def render_shrink(output_mp4, duration=2.0, fps=30):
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
        # Scale decreases from 1.0 down to 0.15 (shrink)
        scale = 1.0 - 0.85 * (t**1.5)
        note_w, note_h = int(900 * scale), int(450 * scale)
        
        img = Image.new("RGB", (w, h), (15, 18, 24))
        d = ImageDraw.Draw(img)
        
        nx = (w - note_w) // 2
        ny = (h - note_h) // 2
        d.rectangle([(nx, ny), (nx + note_w, ny + note_h)], fill=(180, 110, 60), outline=(255, 200, 140), width=4)
        if scale > 0.4:
            d.text((w//2, h//2), "₹500 (1990 VALUE)", fill=(255, 255, 255), anchor="mm")
            
        d.text((w//2, h - 120), f"PURCHASING POWER REMAINING: {int(scale*100)}%", fill=(255, 80, 80), anchor="mm")
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render inflation shrink.")
    parser.add_argument("--output", "-o", type=str, default="inflation_shrink.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.0)
    args = parser.parse_args()
    render_shrink(args.output, args.duration)
