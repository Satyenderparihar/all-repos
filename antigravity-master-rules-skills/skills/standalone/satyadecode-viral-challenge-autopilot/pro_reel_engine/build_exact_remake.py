import math
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = "/storage/emulated/0/SatyaDecode_All_In_One_Video_Skills"
WORK_DIR = "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/scratch/exact_remake"
FRAMES_DIR = os.path.join(WORK_DIR, "frames")
os.makedirs(FRAMES_DIR, exist_ok=True)

REF_VID = "/data/user/0/ai.antigem/files/home/.antigem/uploads/10ae987215754820/cartesia_2026-12-07T05_19_50Z_Satyanarayan-Verma_sonic-3.6-2026-08-27.wav"
LOGO_PNG = "/storage/emulated/0/SatyaDecode_All_In_One_Video_Skills/antigem_logo_clean.png"

FPS = 30
W, H = 720, 1280

def get_font(size):
    for p in [
        "/system/fonts/Roboto-Bold.ttf",
        "/system/fonts/NotoSans-Bold.ttf",
        "/data/user/0/ai.antigem/files/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
    ]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def ease_out_back(t):
    t = max(0.0, min(1.0, t))
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * ((t - 1) ** 3) + c1 * ((t - 1) ** 2)

def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1.0 - (1.0 - t) ** 3

def make_base_bg():
    bg = Image.new("RGBA", (W, H), (8, 5, 16, 255))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([80, 320, 640, 880], fill=(95, 35, 185, 105))
    glow = glow.filter(ImageFilter.GaussianBlur(95))
    return Image.alpha_composite(bg, glow)

BASE_BG = make_base_bg()
LOGO = Image.open(LOGO_PNG).convert("RGBA").resize((170, 170), Image.Resampling.LANCZOS)

def draw_center(draw, text, y, font, fill):
    bb = draw.textbbox((0, 0), text, font=font)
    w = bb[2] - bb[0]
    draw.text(((W - w) // 2, y), text, font=font, fill=fill)

def main():
    dur = 21.50
    total_frames = int(dur * FPS)

    f_small = get_font(24)
    f_med = get_font(34)
    f_big = get_font(56)
    f_num = get_font(120)

    for fn in range(total_frames):
        t = fn / FPS
        frame = BASE_BG.copy()
        d = ImageDraw.Draw(frame)

        if t < 3.2:
            # Scene 1: GOOGLE'S CODING AGENT ON MOBILE + AntiGem Logo
            p1 = ease_out(t / 0.4)
            draw_center(d, "MOBILE CODING AGENT", 110, f_small, (180, 170, 210, int(255 * p1)))
            if t > 0.3:
                p2 = ease_out_back((t - 0.3) / 0.5)
                d.ellipse([245, 195, 475, 425], fill=(95, 35, 185, 120), outline=(210, 150, 255, int(255 * p2)), width=3)
                frame.paste(LOGO, (275, 225), LOGO)
            if t > 0.8:
                p3 = ease_out((t - 0.8) / 0.4)
                draw_center(d, "Antigravity", int(465 + (1 - p3) * 25), f_big, (255, 255, 255, int(255 * p3)))
                d.line([(215, 535), (275, 535)], fill=(175, 85, 255, int(255 * p3)), width=4)

        elif t < 7.2:
            # Scene 2: MY TARGET -> 100 DAYS -> 1 Lakh Rupees
            lt = t - 3.2
            p1 = ease_out(lt / 0.4)
            draw_center(d, "MY TARGET", 150, f_small, (180, 170, 210, int(255 * p1)))
            if lt > 0.3:
                p2 = ease_out_back((lt - 0.3) / 0.45)
                cy = int(280 + (1 - p2) * 50)
                d.rounded_rectangle([75, cy, 645, cy + 320], radius=28, fill=(24, 14, 46, 235), outline=(165, 85, 255, 200), width=2)
                d.text((170, cy + 55), "100", font=f_num, fill=(195, 85, 255, 255))
                d.text((405, cy + 105), "DAYS", font=f_med, fill=(255, 255, 255, 255))
                # Progress bar
                pw = int(380 * ease_out(lt / 2.5))
                d.rounded_rectangle([140, cy + 235, 520, cy + 255], radius=10, fill=(45, 25, 80, 255))
                d.rounded_rectangle([140, cy + 235, 140 + pw, cy + 255], radius=10, fill=(195, 85, 255, 255))
            if lt > 1.2:
                p3 = ease_out((lt - 1.2) / 0.4)
                draw_center(d, "1 Lakh Rupees", 680, f_big, (255, 255, 255, int(255 * p3)))

        elif t < 12.2:
            # Scene 3: DAY 3 -> Just one prompt -> hi antigravity -> AI Reply
            lt = t - 7.2
            d.rounded_rectangle([36, 70, 146, 112], radius=21, fill=(165, 65, 255, 255))
            d.text((58, 78), "DAY 3", font=f_small, fill=(255, 255, 255, 255))

            p1 = ease_out(lt / 0.4)
            draw_center(d, "Just one prompt", 180, f_big, (255, 255, 255, int(255 * p1)))
            d.line([(360, 248), (540, 248)], fill=(175, 85, 255, int(255 * p1)), width=4)

            if lt > 0.6:
                p2 = ease_out_back((lt - 0.6) / 0.4)
                d.rounded_rectangle([60, 320, 660, 405], radius=42, fill=(20, 12, 38, 235), outline=(165, 85, 255, int(220 * p2)), width=2)
                d.text((95, 346), "hi antigravity", font=f_med, fill=(255, 255, 255, 255))
                d.rounded_rectangle([555, 338, 635, 388], radius=25, fill=(165, 65, 255, 255))

            if lt > 1.5:
                p3 = ease_out_back((lt - 1.5) / 0.4)
                d.rounded_rectangle([90, 490, 630, 620], radius=24, fill=(32, 18, 60, 235), outline=(145, 70, 225, int(190 * p3)), width=2)
                d.text((130, 520), "Hi! How are you?", font=f_small, fill=(255, 255, 255, 255))
                d.text((130, 558), "What shall we build today?", font=f_small, fill=(200, 190, 220, 255))

        else:
            # Scene 4: AntiGem Mobile Showcase + 24 MCP + Auto-Run
            lt = t - 12.2
            p1 = ease_out(lt / 0.5)
            draw_center(d, "Now on Mobile: AntiGem", 220, f_med, (255, 255, 255, int(255 * p1)))
            frame.paste(LOGO, (275, 320), LOGO)
            items = ["Antigravity + Claude Code", "24 Active MCP Servers", "Auto-Run + GitHub Sync"]
            for idx, txt in enumerate(items):
                if lt > 0.5 + idx * 0.6:
                    pa = ease_out_back((lt - (0.5 + idx * 0.6)) / 0.4)
                    ay = int(560 + idx * 105 + (1 - pa) * 30)
                    d.rounded_rectangle([100, ay, 620, ay + 78], radius=24, fill=(40, 20, 75, 235), outline=(175, 95, 255, 210), width=2)
                    draw_center(d, txt, ay + 22, f_small, (255, 255, 255, 255))

        frame.convert("RGB").save(os.path.join(FRAMES_DIR, f"f_{fn:04d}.jpg"), quality=90)

    final_mp4 = os.path.join(OUT_DIR, "antigravity_satyanarayan_complete_1080p.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "f_%04d.jpg"),
        "-i", REF_VID,
        "-filter_complex", "[1:a]silenceremove=stop_periods=-1:stop_duration=0.12:stop_threshold=-35dB,atempo=1.18,loudnorm=I=-14:TP=-1.5:LRA=11[aout]", "-map", "0:v", "-map", "[aout]", "-shortest",
        "-vf", "scale=1080:1920:flags=lanczos",
        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", final_mp4
    ], check=True)
    print("DONE_REMAKE:", final_mp4)

if __name__ == "__main__":
    main()
