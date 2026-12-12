#!/usr/bin/env python3
import argparse, json

def build_chapters(topic, total_minutes):
    step = total_minutes / 6
    chapters = [
        ("00:00", f"The Beginning of {topic}"),
        (f"{int(step):02d}:00", f"How The System Was Breached"),
        (f"{int(step*2):02d}:00", f"The Hidden Money Trail"),
        (f"{int(step*3):02d}:00", f"The Turning Point (03:45)"),
        (f"{int(step*4):02d}:00", f"The Evidence Leaks"),
        (f"{int(step*5):02d}:00", f"The Final Truth & Verdict")
    ]
    txt = "\n".join([f"{ts} - {title}" for ts, title in chapters])
    return {
        "status": "success",
        "youtube_description_chapters": txt,
        "google_key_moments_enabled": True
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate SEO chapter timestamps.")
    parser.add_argument("--topic", "-t", type=str, default="Stock Manipulation", help="Video topic")
    parser.add_argument("--minutes", "-m", type=int, default=10, help="Runtime in minutes")
    args = parser.parse_args()
    print(json.dumps(build_chapters(args.topic, args.minutes), indent=2))
