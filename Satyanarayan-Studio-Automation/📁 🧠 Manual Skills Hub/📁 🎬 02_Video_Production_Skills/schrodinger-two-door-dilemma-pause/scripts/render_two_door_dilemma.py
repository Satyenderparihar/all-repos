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

def render_dilemma(output_mp4, duration=3.0, fps=30):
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
        sec_left = 3 - int(t * 3)
        
        img = Image.new("RGB", (w, h), (18, 20, 26))
        d = ImageDraw.Draw(img)
        
        d.text((w//2, 120), "WHAT WOULD YOU CHOOSE? [DECIDE NOW]", fill=(255, 255, 255), anchor="mm")
        
        # Door A
        d.rectangle([(250, 240), (800, 880)], fill=(35, 20, 25), outline=(255, 50, 60), width=5)
        d.text((525, 560), "DOOR A: LIQUIDATE", fill=(255, 200, 200), anchor="mm")
        
        # Door B
        d.rectangle([(1120, 240), (1670, 880)], fill=(20, 30, 40), outline=(0, 200, 255), width=5)
        d.text((1395, 560), "DOOR B: DOUBLE DOWN", fill=(200, 240, 255), anchor="mm")
        
        # Center Timer
        d.ellipse([(w//2 - 60, h//2 - 60), (w//2 + 60, h//2 + 60)], fill=(10, 10, 15), outline=(255, 220, 0), width=4)
        d.text((w//2, h//2), str(max(1, sec_left)), fill=(255, 240, 0), anchor="mm")
        
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render two-door dilemma.")
    parser.add_argument("--output", "-o", type=str, default="two_doors.mp4")
    parser.add_argument("--duration", "-d", type=float, default=3.0)
    args = parser.parse_args()
    render_dilemma(args.output, args.duration)
