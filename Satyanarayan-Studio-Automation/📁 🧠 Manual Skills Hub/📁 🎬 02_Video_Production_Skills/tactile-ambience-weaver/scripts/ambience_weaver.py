#!/usr/bin/env python3
"""Tactile Ambience Weaver - Cinematic Room Tone & Acoustic Bed Engine.
Generates multi-layered acoustic background environments (industrial drone, rain on glass,
marble vault reverb, vintage vinyl tape hiss) to give documentaries cinematic presence.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

AMBIENCE_PROFILES = {
    "noir_investigation": {
        "name": "Dark Noir Interrogation Suite",
        "layers": ["40Hz deep low industrial drone (-24dB)", "soft rain falling on double-pane window (-22dB)", "faint neon fluorescent hum (-28dB)"],
        "recommended_for": "Crime case files, banking exposés, corruption documentaries"
    },
    "tactile_documentary": {
        "name": "Vox Tactile Archive Study",
        "layers": ["analog tape reel hiss (-26dB)", "subtle 33 RPM vinyl micro-crackle (-24dB)", "rhythmic vintage wall clock tick (-26dB)"],
        "recommended_for": "History, economics, psychological evolution"
    },
    "modern_tech": {
        "name": "Silicon Valley Deep Lab",
        "layers": ["server room low airflow wash (-25dB)", "clean high-frequency data hum (-28dB)", "subtle glass room acoustic reverb (-22dB)"],
        "recommended_for": "AI breakthroughs, space exploration, neuroscience"
    }
}


def build_ambience_plan(mood: str = "noir_investigation") -> dict:
    profile = AMBIENCE_PROFILES.get(mood, AMBIENCE_PROFILES["noir_investigation"])
    return {
        "ambience_profile": profile["name"],
        "mood_key": mood,
        "layers": profile["layers"],
        "target_level": "-24dB relative to voiceover (subconscious depth layer)",
        "mastering_law": "Ambience must never compete with spoken dialogue frequencies (1kHz - 4kHz cut)",
        "recommended_usage": profile["recommended_for"]
    }


def main():
    parser = argparse.ArgumentParser(description="Tactile Ambience Weaver")
    parser.add_argument("--mood", choices=list(AMBIENCE_PROFILES.keys()), default="noir_investigation", help="Ambience environment mood")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    plan = build_ambience_plan(args.mood)

    if args.json:
        print(json.dumps(plan, indent=2, ensure_ascii=False))
        return

    print("=" * 65)
    print("🌧️ TACTILE AMBIENCE WEAVER: CINEMATIC ROOM TONE SUITE")
    print("=" * 65)
    print(f"Profile: {plan['ambience_profile']} [{plan['mood_key']}]")
    print(f"Usage: {plan['recommended_usage']}")
    print(f"Loudness Level: {plan['target_level']}")
    print("\n🎧 ACOUSTIC TONE LAYERS:")
    for l in plan["layers"]:
        print(f"  • {l}")
    print("\n💡 MASTERING LAW: " + plan["mastering_law"])
    print("=" * 65)


if __name__ == "__main__":
    main()
