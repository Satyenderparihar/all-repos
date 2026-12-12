import math
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = "/storage/emulated/0/SatyaDecode_All_In_One_Video_Skills"
WORK_DIR = "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/scratch/final_script_reel"
FRAMES_DIR = os.path.join(WORK_DIR, "frames")
os.makedirs(FRAMES_DIR, exist_ok=True)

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
    dur = 34.0
    total_frames = int(dur * FPS)

    f_small = get_font(24)
    f_med = get_font(34)
    f_big = get_font(54)
    f_num = get_font(120)

    for fn in range(total_frames):
        t = fn / FPS
        frame = BASE_BG.copy()
        d = ImageDraw.Draw(frame)

        # Top progress bar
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

        elif t < 15.0:
            lt = t - 10.0
            d.rounded_rectangle([36, 70, 146, 112], radius=21, fill=(165, 65, 255, 255))
            d.text((58, 78), "DAY 1", font=f_small, fill=(255, 255, 255, 255))
            p1 = ease_out(lt / 0.4)
            draw_center(d, "Just one prompt", 180, f_big, (255, 255, 255, int(255 * p1)))
            if lt > 0.5:
                p2 = ease_out_back((lt - 0.5) / 0.4)
                d.rounded_rectangle([60, 320, 660, 405], radius=42, fill=(20, 12, 38, 235), outline=(165, 85, 255, int(220 * p2)), width=2)
                d.text((95, 346), "hi antigravity", font=f_med, fill=(255, 255, 255, 255))
                d.rounded_rectangle([555, 338, 635, 388], radius=25, fill=(165, 65, 255, 255))
            if lt > 1.3:
                p3 = ease_out_back((lt - 1.3) / 0.4)
                d.rounded_rectangle([90, 490, 630, 610], radius=24, fill=(32, 18, 60, 235), outline=(145, 70, 225, int(190 * p3)), width=2)
                d.text((130, 532), "Mind-blowing result!", font=f_med, fill=(255, 255, 255, 255))

        elif t < 23.0:
            lt = t - 15.0
            draw_center(d, "EASY 3-STEP SETUP", 160, f_med, (205, 95, 255, 255))
            steps = [
                "1. GitHub -> Releases -> AntiGem",
                "2. Install 350 MB Update",
                "3. Login with Gmail -> Done!"
            ]
            for idx, st in enumerate(steps):
                if lt > 0.4 + idx * 1.1:
                    pa = ease_out_back((lt - (0.4 + idx * 1.1)) / 0.4)
                    ay = int(320 + idx * 130 + (1 - pa) * 35)
                    d.rounded_rectangle([70, ay, 650, ay + 90], radius=24, fill=(35, 18, 70, 235), outline=(175, 95, 255, 210), width=2)
                    draw_center(d, st, ay + 28, f_small, (255, 255, 255, 255))

        elif t < 28.5:
            lt = t - 23.0
            p1 = ease_out(lt / 0.4)
            draw_center(d, "FIRST TASK =", 320, f_big, (255, 255, 255, int(255 * p1)))
            draw_center(d, "UNBELIEVABLE!", 400, f_big, (205, 95, 255, int(255 * p1)))
            frame.paste(LOGO, (275, 540), LOGO)

        else:
            lt = t - 28.5
            pulse = 0.5 + 0.5 * math.sin(lt * 6.0)
            draw_center(d, "WANT THE GITHUB LINK?", 340, f_med, (255, 255, 255, 255))
            d.rounded_rectangle([120, 480, 600, 575], radius=45, fill=(155, 55, 255, 255), outline=(235, 190, 255, int(180 + 75 * pulse)), width=3)
            draw_center(d, 'COMMENT "GITHUB"', 508, f_med, (255, 255, 255, 255))
            draw_center(d, "LINK STRAIGHT TO YOUR DM!", 640, f_small, (180, 170, 210, 255))

        frame.convert("RGB").save(os.path.join(FRAMES_DIR, f"f_{fn:04d}.jpg"), quality=90)

    final_mp4 = os.path.join(OUT_DIR, "antigravity_final_script_1080p.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "f_%04d.jpg"),
        "-vf", "scale=1080:1920:flags=lanczos",
        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
        final_mp4
    ], check=True)
    print("DONE_FINAL_SCRIPT:", final_mp4)

if __name__ == "__main__":
    main()
