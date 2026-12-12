#!/usr/bin/env python3
import argparse, json

def format_title(core_topic, stakes_word):
    templates = [
        f"{stakes_word}: {core_topic} Exposed",
        f"The Truth Behind {core_topic}",
        f"How {core_topic} Stole Billions",
        f"The Untold Story of {core_topic}"
    ]
    valid = []
    for t in templates:
        t_clean = t[:48]
        valid.append({
            "title": t_clean,
            "char_count": len(t_clean),
            "mobile_safe": len(t_clean) <= 48,
            "first_3_words_hook": " ".join(t_clean.split()[:3])
        })
    return {"status": "success", "variants": valid}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate mobile-safe high CTR titles.")
    parser.add_argument("--topic", "-t", type=str, default="Crypto Crash", help="Core topic")
    parser.add_argument("--stakes", "-s", type=str, default="INSIDE SCAM", help="High-stakes trigger word")
    args = parser.parse_args()
    print(json.dumps(format_title(args.topic, args.stakes), indent=2))
