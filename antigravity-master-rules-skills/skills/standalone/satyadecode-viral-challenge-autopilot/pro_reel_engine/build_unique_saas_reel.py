import math
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = "/storage/emulated/0/SatyaDecode_All_In_One_Video_Skills"
WORK_DIR = "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/scratch/unique_saas_reel"
FRAMES_DIR = os.path.join(WORK_DIR, "frames")
os.makedirs(FRAMES_DIR, exist_ok=True)

LOGO_PNG = "/storage/emulated/0/SatyaDecode_All_In_One_Video_Skills/antigem_logo_clean.png"
YT_S1 = "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/scratch/yt_scan/t_360.jpg"
YT_S2 = "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/scratch/yt_scan/t_120.jpg"
WAV = "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/scratch/smooth_voice.wav"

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

def prep_yt_card(path, tw, th):
    im = Image.open(path).convert("RGB")
    iw, ih = im.size
    # Crop center phone screen from 16:9 YouTube frame
    cw = int(ih * 0.56)
    cx = (iw - cw) // 2
    cropped = im.crop((cx, 0, cx + cw, ih)).resize((tw, th), Image.Resampling.LANCZOS)
    mask = Image.new("L", (tw, th), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, tw, th], radius=24, fill=255)
    out = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    out.paste(cropped, (0, 0), mask)
    return out

CARD_1 = prep_yt_card(YT_S1, 300, 530)
CARD_2 = prep_yt_card(YT_S2, 280, 495)

def draw_center(draw, text, y, font, fill):
    bb = draw.textbbox((0, 0), text, font=font)
    w = bb[2] - bb[0]
    draw.text(((W - w) // 2, y), text, font=font, fill=fill)

def main():
    dur = 29.0
    total_frames = int(dur * FPS)

    f_small = get_font(24)
    f_med = get_font(34)
    f_big = get_font(54)
    f_num = get_font(120)

    for fn in range(total_frames):
        t = fn / FPS
        frame = BASE_BG.copy()
        d = ImageDraw.Draw(frame)

        prog_w = int(W * (t / dur))
        d.rectangle([0, 0, W, 6], fill=(30, 20, 50, 255))
        d.rectangle([0, 0, prog_w, 6], fill=(185, 80, 255, 255))

        if t < 5.0:
            p1 = ease_out(t / 0.4)
            draw_center(d, "GOOGLE'S ANTIGRAVITY", 120, f_small, (180, 170, 210, int(255 * p1)))
            if t > 0.3:
                p2 = ease_out_back((t - 0.3) / 0.5)
                d.ellipse([245, 210, 475, 440], fill=(95, 35, 185, 120), outline=(210, 150, 255, int(255 * p2)), width=3)
                frame.paste(LOGO, (275, 240), LOGO)
            if t > 0.8:
                p3 = ease_out((t - 0.8) / 0.4)
                draw_center(d, "NOW ON MOBILE", int(490 + (1 - p3) * 25), f_big, (255, 255, 255, int(255 * p3)))

        elif t < 10.0:
            lt = t - 5.0
            p1 = ease_out(lt / 0.4)
            draw_center(d, "MY TARGET", 150, f_small, (180, 170, 210, int(255 * p1)))
            if lt > 0.3:
                p2 = ease_out_back((lt - 0.3) / 0.45)
                cy = int(280 + (1 - p2) * 50)
                d.rounded_rectangle([75, cy, 645, cy + 320], radius=28, fill=(24, 14, 46, 235), outline=(165, 85, 255, 200), width=2)
                d.text((170, cy + 55), "100", font=f_num, fill=(195, 85, 255, 255))
                d.text((405, cy + 105), "DAYS", font=f_med, fill=(255, 255, 255, 255))
                pw = int(380 * ease_out(lt / 2.2))
                d.rounded_rectangle([140, cy + 235, 520, cy + 255], radius=10, fill=(45, 25, 80, 255))
                d.rounded_rectangle([140, cy + 235, 140 + pw, cy + 255], radius=10, fill=(195, 85, 255, 255))
            if lt > 1.2:
                p3 = ease_out((lt - 1.2) / 0.4)
                draw_center(d, "1,00,000 RUPEES", 680, f_big, (255, 255, 255, int(255 * p3)))

        elif t < 15.5:
            lt = t - 10.0
            d.rounded_rectangle([36, 70, 146, 112], radius=21, fill=(165, 65, 255, 255))
            d.text((58, 78), "DAY 1", font=f_small, fill=(255, 255, 255, 255))
            p1 = ease_out(lt / 0.4)
            draw_center(d, "Just one prompt", 160, f_big, (255, 255, 255, int(255 * p1)))
            if lt > 0.4:
                p2 = ease_out_back((lt - 0.4) / 0.4)
                d.rounded_rectangle([60, 250, 660, 325], radius=38, fill=(20, 12, 38, 235), outline=(165, 85, 255, int(220 * p2)), width=2)
                d.text((95, 270), "hi antigravity", font=f_med, fill=(255, 255, 255, 255))
            if lt > 0.9:
                p3 = ease_out_back((lt - 0.9) / 0.5)
                sy = int(370 + (1 - p3) * 60)
                d.rounded_rectangle([206, sy - 4, 514, sy + 534], radius=28, outline=(185, 95, 255, 220), width=3)
                frame.paste(CARD_1, (210, sy), CARD_1)

        elif t < 23.5:
            lt = t - 15.5
            draw_center(d, "EASY 3-STEP SETUP", 110, f_med, (205, 95, 255, 255))
            if lt > 0.3:
                p_img = ease_out_back((lt - 0.3) / 0.5)
                sy = int(190 + (1 - p_img) * 50)
                d.rounded_rectangle([216, sy - 4, 504, sy + 499], radius=28, outline=(185, 95, 255, 220), width=3)
                frame.paste(CARD_2, (220, sy), CARD_2)
            steps = [
                "1. GitHub -> Releases -> AntiGem",
                "2. Install 350 MB Update",
                "3. Login with Gmail -> Done!"
            ]
            for idx, st in enumerate(steps):
                if lt > 0.8 + idx * 1.1:
                    pa = ease_out_back((lt - (0.8 + idx * 1.1)) / 0.4)
                    ay = int(730 + idx * 95 + (1 - pa) * 25)
                    d.rounded_rectangle([70, ay, 650, ay + 74], radius=22, fill=(35, 18, 70, 235), outline=(175, 95, 255, 210), width=2)
                    draw_center(d, st, ay + 22, f_small, (255, 255, 255, 255))

        else:
            lt = t - 23.5
            pulse = 0.5 + 0.5 * math.sin(lt * 6.0)
            frame.paste(LOGO, (275, 200), LOGO)
            draw_center(d, "WANT THE GITHUB LINK?", 430, f_med, (255, 255, 255, 255))
            d.rounded_rectangle([120, 520, 600, 615], radius=45, fill=(155, 55, 255, 255), outline=(235, 190, 255, int(180 + 75 * pulse)), width=3)
            draw_center(d, 'COMMENT "GITHUB"', 548, f_med, (255, 255, 255, 255))
            draw_center(d, "LINK STRAIGHT TO YOUR DM!", 680, f_small, (180, 170, 210, 255))

        frame.convert("RGB").save(os.path.join(FRAMES_DIR, f"f_{fn:04d}.jpg"), quality=90)

    final_mp4 = os.path.join(OUT_DIR, "antigravity_unique_saas_youtube_1080p.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "f_%04d.jpg"),
        "-i", WAV,
        "-map", "0:v", "-map", "1:a", "-shortest",
        "-vf", "scale=1080:1920:flags=lanczos",
        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", final_mp4
    ], check=True)
    print("DONE_UNIQUE_SAAS:", final_mp4)

if __name__ == "__main__":
    main()
