#!/usr/bin/env python3
import os, sys, json, argparse

def direct_topic(word, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    plan = {
        "topic": word,
        "viral_angle": f"The Dark Truth of {word}",
        "style": "documentary",
        "duration": "45s",
        "status": "ready_to_synthesize"
    }
    with open(os.path.join(output_dir, "AUTOPILOT_PLAN.json"), 'w') as f:
        json.dump(plan, f, indent=2)
    print(f"✅ One-Word Autopilot Blueprint Initialized for '{word}' in {output_dir}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--word", "-w", required=True)
    parser.add_argument("--output_dir", "-o", default=".")
    args = parser.parse_args()
    direct_topic(args.word, args.output_dir)
