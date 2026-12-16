#!/usr/bin/env python3
import argparse, json

def build_payoff_beat(thumbnail_promise, total_runtime_sec):
    payoff_sec = int(total_runtime_sec * 0.75)
    m = payoff_sec // 60
    s = payoff_sec % 60
    return {
        "status": "success",
        "thumbnail_promise": thumbnail_promise,
        "payoff_timestamp": f"{m:02d}:{s:02d}",
        "three_beat_payoff_structure": [
            "Beat 1 (Tension Vacuum): Cut all background music to complete 0-dB silence.",
            f"Beat 2 (The Core Reveal): Deliver the exact answer to '{thumbnail_promise}' in bold on-screen typography.",
            "Beat 3 (Sub-bass Shockwave): Hit 40Hz sub-bass impact and bloom colors to full vibrancy."
        ],
        "viewer_survey_alignment": "Triggers 'Informative' and 'Loved it' survey response signals."
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Calculate exact payoff moment timing and structure.")
    parser.add_argument("--promise", "-p", type=str, default="Where did the $100M go?", help="Thumbnail promise")
    parser.add_argument("--runtime", "-r", type=int, default=600, help="Total runtime in seconds")
    args = parser.parse_args()
    print(json.dumps(build_payoff_beat(args.promise, args.runtime), indent=2))
