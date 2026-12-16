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

def render_qr(output_mp4, duration=2.0, fps=30):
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
        img = Image.new("RGB", (w, h), (14, 18, 26))
        d = ImageDraw.Draw(img)
        
        # QR Box in corner
        qx, qy = 1450, 650
        qw = 360
        d.rectangle([(qx, qy), (qx + qw, qy + qw)], fill=(20, 30, 45), outline=(0, 240, 255), width=4)
        
        # Mock QR Matrix
        for rx in range(6):
            for ry in range(6):
                if (rx + ry) % 2 == 0:
                    d.rectangle([(qx + 40 + rx*46, qy + 40 + ry*46), (qx + 75 + rx*46, qy + 75 + ry*46)], fill=(0, 255, 220))
                    
        # Scanning laser line
        scan_y = int(qy + 20 + ((t * 3) % 1.0) * (qw - 40))
        d.line([(qx + 10, scan_y), (qx + qw - 10, scan_y)], fill=(255, 30, 60), width=3)
        d.text((qx + qw//2, qy + qw + 35), "SCAN FOR CASE FILE PDF", fill=(0, 240, 255), anchor="mm")
        
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render hologram QR.")
    parser.add_argument("--output", "-o", type=str, default="qr_pop.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.0)
    args = parser.parse_args()
    render_qr(args.output, args.duration)
