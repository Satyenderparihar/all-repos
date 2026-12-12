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

def render_chat(output_mp4, duration=2.5, fps=30):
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
        img = Image.new("RGB", (w, h), (18, 22, 28))
        d = ImageDraw.Draw(img)
        
        # Phone frame in center
        pw, ph = 600, 950
        px = (w - pw) // 2
        py = (h - ph) // 2
        d.rectangle([(px, py), (px + pw, py + ph)], fill=(28, 34, 44), outline=(50, 60, 75), width=3)
        
        # Chat Header
        d.rectangle([(px, py), (px + pw, py + 80)], fill=(36, 44, 58))
        d.text((px + 30, py + 40), "🔒 Signal Encrypted [TOP SECRET]", fill=(0, 240, 200), anchor="lm")
        
        # Bubble 1 (Incoming)
        d.rectangle([(px + 30, py + 120), (px + 450, py + 200)], fill=(48, 56, 72))
        d.text((px + 50, py + 160), "Has the wire transfer cleared?", fill=(255, 255, 255), font=get_hud_font(26), anchor="lm")
        
        # Bubble 2 (Outgoing) - Appears at t > 0.4
        if t > 0.4:
            d.rectangle([(px + 150, py + 230), (px + 570, py + 310)], fill=(0, 140, 220))
            d.text((px + 170, py + 270), "$50,000,000 sent to Swiss account.", fill=(255, 255, 255), font=get_hud_font(26), anchor="lm")
            
        # Typing indicator if t <= 0.4
        if t <= 0.4:
            d.text((px + 50, py + 230), "Typing...", fill=(140, 150, 170), anchor="lm")
            
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render chat leak.")
    parser.add_argument("--output", "-o", type=str, default="chat_leak.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.5)
    args = parser.parse_args()
    render_chat(args.output, args.duration)
