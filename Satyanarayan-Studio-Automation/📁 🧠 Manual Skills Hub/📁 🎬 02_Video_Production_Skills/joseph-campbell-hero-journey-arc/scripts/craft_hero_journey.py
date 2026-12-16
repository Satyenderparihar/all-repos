#!/usr/bin/env python3
import os, sys, argparse

BEATS = [
    "1. Ordinary Reality (The Illusion)",
    "2. Call to Adventure (The Glitch)",
    "3. Resistance & Fear (The Warning)",
    "4. The Mentor / Secret Tool (The Clue)",
    "5. The Crossing of Threshold (No Turning Back)",
    "6. The Abyss / Climax (The True Betrayal)",
    "7. The Rebirth (The Awakening)",
    "8. Return with the Truth (The Transformed Viewer)"
]

def craft_journey(topic):
    print(f"✅ Joseph Campbell 8-Beat Mythic Story Arc Scripted for '{topic}':")
    for b in BEATS:
        print(f"   • {b}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", "-t", default="Financial Freedom")
    args = parser.parse_args()
    craft_journey(args.topic)
