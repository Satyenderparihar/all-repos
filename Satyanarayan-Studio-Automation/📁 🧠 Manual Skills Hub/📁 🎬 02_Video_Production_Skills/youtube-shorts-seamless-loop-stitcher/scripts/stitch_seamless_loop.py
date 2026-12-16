#!/usr/bin/env python3
import argparse, json

def design_loop(topic, opening_phrase):
    closing = f"And that is the exact reason why {opening_phrase.lower()}"
    return {
        "status": "success",
        "seamless_closing_sentence": closing,
        "opening_sentence": opening_phrase,
        "combined_loop_preview": f"...{closing} -> [LOOP FRAME 0] -> {opening_phrase}...",
        "target_apv": "125%+"
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Design infinite seamless loop.")
    parser.add_argument("--topic", "-t", type=str, default="Inflation")
    parser.add_argument("--open", "-o", type=str, default="This 1 Rupee coin is legally worth 1000 Rupees.")
    args = parser.parse_args()
    print(json.dumps(design_loop(args.topic, args.open), indent=2))
