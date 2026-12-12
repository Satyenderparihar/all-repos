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

def render_matrix(output_mp4, duration=2.5, fps=30):
    w, h = 1920, 1080
    total_frames = int(duration * fps)
    
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{w}x{h}", "-pix_fmt", "rgb24", "-r", str(fps),
        "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
        output_mp4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    
    columns = [random.randint(0, 1080) for _ in range(40)]
    
    for i in range(total_frames):
        t = i / total_frames
        img = Image.new("RGB", (w, h), (10, 12, 16))
        d = ImageDraw.Draw(img)
        
        # Cascading columns
        for c_idx, start_y in enumerate(columns):
            cx = 40 + c_idx * 48
            cy = (start_y + i * 25) % 1080
            d.text((cx, cy), f"-${random.randint(1000, 999999):,}", fill=(220, 40, 50), anchor="mm")
            
        # Freeze suspicious highlight at t > 0.5
        if t > 0.5:
            d.rectangle([(w//2 - 450, h//2 - 80), (w//2 + 450, h//2 + 80)], fill=(20, 20, 30), outline=(255, 30, 40), width=6)
            d.text((w//2, h//2), "FLAGGED TRANSFER: -$500,000,000 [SWISS LEAK]", fill=(255, 240, 240), anchor="mm")
            
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render matrix bank ledger.")
    parser.add_argument("--output", "-o", type=str, default="matrix_ledger.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.5)
    args = parser.parse_args()
    render_matrix(args.output, args.duration)
