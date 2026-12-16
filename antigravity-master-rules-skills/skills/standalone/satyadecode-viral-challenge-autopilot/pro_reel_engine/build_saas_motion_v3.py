import math
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = "/storage/emulated/0/SatyaDecode_All_In_One_Video_Skills"
WORK_DIR = "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/scratch/saas_motion_v3"
FRAMES_DIR = os.path.join(WORK_DIR, "frames")
os.makedirs(FRAMES_DIR, exist_ok=True)

WAV = "/data/user/0/ai.antigem/files/home/.antigem/uploads/10ae987215754820/cartesia_2026-12-07T05_19_50Z_Satyanarayan-Verma_sonic-3.6-2026-08-27.wav"
ICON_IMG = "/storage/emulated/0/SatyaDecode_All_In_One_Video_Skills/antigem_logo_clean.png"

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
    gd.ellipse([80, 320, 640, 880], fill=(105, 40, 195, 110))
    glow = glow.filter(ImageFilter.GaussianBlur(95))
    bg = Image.alpha_composite(bg, glow)

    return bg

BASE_BG = make_base_bg()
ICON_RAW = Image.open(ICON_IMG).convert("RGBA").resize((156, 138), Image.Resampling.LANCZOS)
ICON_MASK = Image.new("L", (156, 138), 0)
ImageDraw.Draw(ICON_MASK).rounded_rectangle([0, 0, 156, 138], radius=26, fill=255)

def draw_center(draw, text, y, font, fill):
    bb = draw.textbbox((0, 0), text, font=font)
    w = bb[2] - bb[0]
    draw.text(((W - w) // 2, y), text, font=font, fill=fill)

CAPTIONS = [
    (0.0, 2.7, "₹1 LAKH KA LAPTOP?"),
    (2.7, 5.4, "YA SIRF AAPKA PHONE!"),
    (5.4, 8.3, "MILIYE ANTIGEM APP SE"),
    (8.3, 11.2, "5+ AI AGENTS EK SAATH"),
    (11.2, 14.0, "24 ACTIVE MCP SERVERS"),
    (14.0, 16.5, "AUTO-RUN + GITHUB SYNC"),
    (16.5, 19.0, "PHONE = AI SUPERCOMPUTER"),
    (19.0, 21.5, "FOLLOW FOR MORE AI HACKS"),
]

def main():
    total_dur = 21.5
    total_frames = int(total_dur * FPS)

    f_title = get_font(48)
    f_sub = get_font(44)
    f_pill = get_font(26)
    f_big = get_font(205)
    f_cap = get_font(30)

    for fn in range(total_frames):
        t = fn / FPS
        frame = BASE_BG.copy()
        d = ImageDraw.Draw(frame)

        # Top glowing progress bar
        prog_w = int(W * (t / total_dur))
        d.rectangle([0, 0, W, 8], fill=(30, 20, 50, 255))
        d.rectangle([0, 0, prog_w, 8], fill=(185, 80, 255, 255))

        pulse = 0.5 + 0.5 * math.sin(t * 5.0)

        if t < 5.4:
            p1 = ease_out(t / 0.45)
            y_t = int(190 + (1 - p1) * 45)
            a1 = int(255 * p1)
            draw_center(d, "Code on a Phone", y_t, f_title, (255, 255, 255, a1))
            draw_center(d, "with zero laptop?", y_t + 62, f_title, (150, 140, 175, a1))

            if t > 0.5:
                p2 = ease_out_back((t - 0.5) / 0.55)
                cy = int(430 + (1 - p2) * 70)
                d.rounded_rectangle([100, cy, 620, cy + 410], radius=28, fill=(24, 14, 46, 238), outline=(165, 85, 255, 220), width=2)
                for idx, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
                    d.ellipse([130 + idx * 24, cy + 24, 144 + idx * 24, cy + 38], fill=(*col, 255))
                frame.paste(ICON_RAW, (282, cy + 92), ICON_MASK)
                if t > 1.1:
                    p3 = ease_out_back((t - 1.1) / 0.4)
                    by = int(cy + 278 + (1 - p3) * 20)
                    glow_a = int(180 + 75 * pulse)
                    d.rounded_rectangle([195, by, 525, by + 66], radius=33, fill=(155, 55, 255, 255), outline=(225, 175, 255, glow_a), width=2)
                    draw_center(d, "ANTIGEM MOBILE", by + 17, f_pill, (255, 255, 255, 255))

        elif t < 11.2:
            lt = t - 5.4
            p1 = ease_out(lt / 0.4)
            draw_center(d, "5+ AI Agents", int(170 + (1 - p1) * 30), f_sub, (255, 255, 255, int(255 * p1)))
            draw_center(d, "inside one app", int(228 + (1 - p1) * 30), f_sub, (150, 140, 175, int(255 * p1)))

            agents = ["Antigravity", "Claude Code", "OpenCode", "Codex", "On-Device AI"]
            for idx, ag in enumerate(agents):
                st = 0.35 + idx * 0.42
                if lt > st:
                    pa = ease_out_back((lt - st) / 0.38)
                    ay = int(365 + idx * 96 + (1 - pa) * 35)
                    d.rounded_rectangle([130, ay, 590, ay + 74], radius=22, fill=(45, 24, 85, 238), outline=(185, 110, 255, 210), width=2)
                    draw_center(d, ag, ay + 20, f_pill, (255, 255, 255, 255))

        elif t < 16.5:
            lt = t - 11.2
            val = min(24, int(ease_out(lt / 1.3) * 24))
            draw_center(d, str(val), 410, f_big, (205, 95, 255, 255))
            if lt > 0.5:
                p2 = ease_out((lt - 0.5) / 0.4)
                draw_center(d, "ACTIVE MCP SERVERS", 650, get_font(32), (165, 155, 190, int(255 * p2)))
            if lt > 1.0:
                p3 = ease_out_back((lt - 1.0) / 0.4)
                by = int(745 + (1 - p3) * 25)
                d.rounded_rectangle([130, by, 590, by + 72], radius=36, fill=(155, 55, 255, 255), outline=(225, 175, 255, 230), width=2)
                draw_center(d, "AUTO-RUN + GITHUB SYNC", by + 20, get_font(24), (255, 255, 255, 255))

        else:
            lt = t - 16.5
            p1 = ease_out(lt / 0.4)
            draw_center(d, "Your Phone is Now", int(360 + (1 - p1) * 30), f_sub, (255, 255, 255, int(255 * p1)))
            draw_center(d, "an AI Supercomputer", int(420 + (1 - p1) * 30), f_sub, (205, 95, 255, int(255 * p1)))
            if lt > 0.45:
                p2 = ease_out_back((lt - 0.45) / 0.4)
                by = int(580 + (1 - p2) * 30)
                glow_a = int(180 + 75 * pulse)
                d.rounded_rectangle([145, by, 575, by + 82], radius=41, fill=(155, 55, 255, 255), outline=(235, 190, 255, glow_a), width=3)
                draw_center(d, "TRY ANTIGEM NOW", by + 24, get_font(28), (255, 255, 255, 255))

        # Bottom Kinetic Caption Pill
        for s_t, e_t, cap_txt in CAPTIONS:
            if s_t <= t < e_t:
                bb = d.textbbox((0, 0), cap_txt, font=f_cap)
                cw = bb[2] - bb[0]
                cx = (W - cw) // 2
                d.rounded_rectangle([cx - 24, 1110, cx + cw + 24, 1170], radius=18, fill=(18, 10, 34, 225), outline=(165, 85, 255, 180), width=2)
                d.text((cx, 1123), cap_txt, font=f_cap, fill=(255, 230, 0, 255))
                break

        frame.convert("RGB").save(os.path.join(FRAMES_DIR, f"f_{fn:04d}.jpg"), quality=90)

    final_mp4 = os.path.join(OUT_DIR, "antigravity_saas_motion_1080p_best.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "f_%04d.jpg"),
        "-i", WAV,
        "-filter_complex", "[1:a]silenceremove=stop_periods=-1:stop_duration=0.12:stop_threshold=-35dB,atempo=1.18,loudnorm=I=-14:TP=-1.5:LRA=11[aout]",
        "-map", "0:v", "-map", "[aout]", "-shortest",
        "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-vf", "scale=1080:1920:flags=lanczos", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", final_mp4
    ], check=True)
    print("DONE_V3:", final_mp4)

if __name__ == "__main__":
    main()
