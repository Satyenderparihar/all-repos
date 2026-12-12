#!/usr/bin/env python3
"""Viral Retention Director - Hook & Pacing Architecture Engine.
Generates 5 psychological retention hooks, pattern interrupts, and micro-beat SFX markers.
"""
import argparse
import json
import re
import sys
from pathlib import Path

FRAMEWORKS = [
    {
        "id": "curiosity_gap",
        "name": "The Curiosity Gap (A-vs-B Knowledge Gap)",
        "formula": "Aapko lagta hai {topic} simple hai, lekin ye 1 chhota secret sab badal dega...",
        "sfx_open": "cinematic_sub_bass_drop",
        "interrupt_at": 1.4,
        "energy": "High Tension",
        "retention_target": "78%+"
    },
    {
        "id": "high_stakes",
        "name": "High-Stakes Danger / Immediate Consequence",
        "formula": "Agar aapne ye galti agle 30 seconds me nahi samjhi, to {topic} aapko barbaad kar sakta hai...",
        "sfx_open": "heavy_impact_thud",
        "interrupt_at": 1.1,
        "energy": "Urgent Alarm",
        "retention_target": "82%+"
    },
    {
        "id": "reverse_outcome",
        "name": "Reverse Outcome (Climax-First Cold Open)",
        "formula": "Ye wahi moment hai jab {topic} ka pura sach saamne aaya...",
        "sfx_open": "glitch_riser_snap",
        "interrupt_at": 1.6,
        "energy": "Shock / Mystery",
        "retention_target": "80%+"
    },
    {
        "id": "paradox_truth",
        "name": "The Absurd Paradox (Disrupting Common Belief)",
        "formula": "Log sochte hain {topic} sach hai, lekin asal me ye 100% jhooth hai...",
        "sfx_open": "record_scratch_halt",
        "interrupt_at": 1.2,
        "energy": "Disbelief / Challenge",
        "retention_target": "85%+"
    },
    {
        "id": "pattern_interrupt",
        "name": "Visual & Audio Pattern Interrupt (Direct Halt)",
        "formula": "Ruko! Agle 45 seconds ke liye screen par dhyan do, kyunki {topic}...",
        "sfx_open": "whoosh_slam_hit",
        "interrupt_at": 0.8,
        "energy": "Direct Command",
        "retention_target": "88%+"
    }
]


def score_hook(text: str) -> dict:
    words = text.split()
    word_count = len(words)
    duration_est = word_count / 2.7  # ~160 wpm conversational pace
    char_len = len(text)
    
    # Heuristics
    has_curiosity = bool(re.search(r"(sach|jhooth|raaz|secret|galti|khatra|kyun|kaise|1|30)", text, re.I))
    has_urgency = bool(re.search(r"(ruko|dhyan|barbaad|turant|agli|abhi)", text, re.I))
    too_long = duration_est > 4.5
    
    score = 7.0
    if has_curiosity:
        score += 1.5
    if has_urgency:
        score += 1.0
    if too_long:
        score -= 2.0
    
    score = max(1.0, min(10.0, score))
    return {
        "score": round(score, 1),
        "word_count": word_count,
        "duration_est_sec": round(duration_est, 2),
        "char_len": char_len,
        "pace_status": "OPTIMAL (<3.5s)" if duration_est <= 3.5 else "TOO SLOW (>3.5s)"
    }


def generate_hooks(topic: str, custom_angle: str = "") -> list:
    results = []
    clean_topic = topic.strip()
    for fw in FRAMEWORKS:
        text = fw["formula"].format(topic=clean_topic)
        if custom_angle:
            text = f"{text} — {custom_angle}"
        metrics = score_hook(text)
        results.append({
            "framework": fw["name"],
            "hook_text": text,
            "metrics": metrics,
            "sfx_trigger": {
                "0.0s": fw["sfx_open"],
                f"{fw['interrupt_at']}s": "visual_zoom_punch_in + tape_stop_sfx"
            },
            "retention_projection": fw["retention_target"]
        })
    return results


def main():
    parser = argparse.ArgumentParser(description="Viral Retention Director - Hook Generator")
    parser.add_argument("topic", help="Video topic or core theme")
    parser.add_argument("--angle", default="", help="Optional specific angle or twist")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    hooks = generate_hooks(args.topic, args.angle)

    if args.json:
        print(json.dumps(hooks, indent=2, ensure_ascii=False))
        return

    print("=" * 65)
    print(f"🔥 VIRAL RETENTION DIRECTOR: 3-SECOND HOOK MASTER FOR '{args.topic}'")
    print("=" * 65)
    for i, h in enumerate(hooks, 1):
        m = h["metrics"]
        print(f"\n[{i}] {h['framework']} — Score: {m['score']}/10 ({m['pace_status']})")
        print(f"    🗣️ Spoken Hook: \"{h['hook_text']}\"")
        print(f"    ⏱️ Duration: ~{m['duration_est_sec']}s ({m['word_count']} words, {m['char_len']} chars)")
        print(f"    🎵 SFX Choreography:")
        for t, sfx in h["sfx_trigger"].items():
            print(f"       • {t}: {sfx}")
        print(f"    📈 Projected 3-Sec Retention: {h['retention_projection']}")
    print("\n" + "=" * 65)
    print("💡 DIRECTORIAL RULE: Ensure Frame 0 starts with immediate high volume dialogue.")
    print("   ZERO intro logo, ZERO 'Hello guys', ZERO 3-second animated title cards!")
    print("=" * 65)


if __name__ == "__main__":
    main()
