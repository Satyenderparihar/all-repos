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

def render_mugshot(output_mp4, duration=2.0, fps=30):
    w, h = 1920, 1080
    total_frames = int(duration * fps)
    
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{w}x{h}", "-pix_fmt", "rgb24", "-r", str(fps),
        "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
        output_mp4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    
    suspects = ["SUSPECT #1: THE BROKER", "SUSPECT #2: THE HACKER", "SUSPECT #3: THE INSIDER"]
    for i in range(total_frames):
        t = i / total_frames
        s_idx = min(len(suspects) - 1, int(t * len(suspects)))
        
        img = Image.new("RGB", (w, h), (35, 35, 40))
        d = ImageDraw.Draw(img)
        
        # Height measurement lines
        for y_ft, inches in [(300, "6' 2\""), (400, "5' 10\""), (500, "5' 6\""), (600, "5' 2\"")]:
            d.line([(400, y_ft), (1520, y_ft)], fill=(70, 70, 75), width=2)
            d.text((380, y_ft), inches, fill=(150, 150, 150), anchor="rm")
            
        # Placard in front
        d.rectangle([(w//2 - 300, 750), (w//2 + 300, 880)], fill=(10, 10, 12), outline=(200, 200, 200), width=4)
        d.text((w//2, 815), suspects[s_idx], fill=(255, 255, 255), anchor="mm")
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render mugshot lineup.")
    parser.add_argument("--output", "-o", type=str, default="mugshot_lineup.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.0)
    args = parser.parse_args()
    render_mugshot(args.output, args.duration)
