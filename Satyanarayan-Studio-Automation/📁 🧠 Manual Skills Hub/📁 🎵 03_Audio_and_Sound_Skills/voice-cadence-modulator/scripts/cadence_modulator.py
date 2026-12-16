#!/usr/bin/env python3
"""Voice Cadence & Emotion Modulator - AI Voiceover Cadence Engineering Engine.
Analyzes voiceover scripts and injects precise emotional cadence, breath pauses,
and pregnant micro-silences to eliminate robotic monotone and maximize suspense.
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

CADENCE_PROFILES = {
    "suspense_reveal": {"speed": 0.94, "pre_pause": 0.35, "post_pause": 0.50, "tone": "Low Conspiratorial Whisper"},
    "urgent_warning": {"speed": 1.12, "pre_pause": 0.10, "post_pause": 0.30, "tone": "Fast Urgent Staccato"},
    "shocking_stat": {"speed": 0.96, "pre_pause": 0.25, "post_pause": 0.60, "tone": "Heavy Analytical Authority"},
    "conversational": {"speed": 1.00, "pre_pause": 0.15, "post_pause": 0.25, "tone": "Natural Engaging Pace"}
}


def modulate_script(lines_tsv: Path, out_tsv: Path) -> list:
    out_tsv.parent.mkdir(parents=True, exist_ok=True)
    results = []

    if not lines_tsv.exists():
        sample = [
            "Lekin asal kahani yahan khatam nahi hoti",
            "Agle 30 second me jo hua, usne pure bank ko hila kar rakh diya",
            "Aur ye wahi galti hai jo 90% log har mahine karte hain"
        ]
        raw_lines = sample
    else:
        raw_lines = []
        with open(lines_tsv, "r", encoding="utf-8") as f:
            reader = csv.reader(f, delimiter="\t")
            for r in reader:
                if r and not r[0].startswith("#"):
                    raw_lines.append(r[0].strip())

    modulated_rows = []
    for line in raw_lines:
        lower = line.lower()
        if any(w in lower for w in ["secret", "raaz", "sach", "jhooth", "chupchap", "hidden"]):
            profile_key = "suspense_reveal"
        elif any(w in lower for w in ["khatra", "barbaad", "trap", "ruko", "warning", "danger"]):
            profile_key = "urgent_warning"
        elif any(w in lower for w in ["₹", "crore", "lakh", "percent", "%", "number", "loss"]):
            profile_key = "shocking_stat"
        else:
            profile_key = "conversational"

        p = CADENCE_PROFILES[profile_key]
        modulated_rows.append([line, f"{p['post_pause']:.2f}", p["speed"], profile_key])
        results.append({
            "line": line,
            "profile": profile_key,
            "speed_multiplier": p["speed"],
            "pregnant_pause_sec": p["post_pause"],
            "emotional_tone": p["tone"]
        })

    with open(out_tsv, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(["#line", "gap", "speed", "cadence_profile"])
        for row in modulated_rows:
            writer.writerow(row)

    return results


def main():
    parser = argparse.ArgumentParser(description="Voice Cadence & Emotion Modulator")
    parser.add_argument("--lines", type=Path, default=Path("LINES.tsv"), help="Input LINES.tsv path")
    parser.add_argument("--output", type=Path, default=Path("LINES_MODULATED.tsv"), help="Output modulated LINES.tsv")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    res = modulate_script(args.lines, args.output)

    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return

    print("=" * 65)
    print("🎙️ VOICE CADENCE & EMOTION MODULATOR: SUSPENSE TIMING ENGINE")
    print("=" * 65)
    print(f"Target Output: {args.output}")
    print(f"Total Lines Modulated: {len(res)}")
    print("\nSAMPLE MODULATED BEATS:")
    for i, r in enumerate(res[:3], 1):
        print(f"  [{i}] \"{r['line'][:40]}...\"")
        print(f"      Profile: {r['profile']} | Speed: {r['speed_multiplier']}x | Pause Gap: {r['pregnant_pause_sec']}s")
        print(f"      Tone: {r['emotional_tone']}")
    print("\n" + "=" * 65)


if __name__ == "__main__":
    main()
