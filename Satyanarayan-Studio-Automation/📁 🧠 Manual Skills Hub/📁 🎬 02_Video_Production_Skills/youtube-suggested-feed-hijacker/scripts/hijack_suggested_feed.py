#!/usr/bin/env python3
import argparse, json

def build_suggested_package(competitor_title, competitor_duration_sec, topic_keywords):
    target_duration = competitor_duration_sec * 0.95
    tags = [k.strip() for k in topic_keywords.split(",") if k.strip()]
    semantic_cluster = [
        f"{competitor_title} exposed",
        f"truth behind {tags[0] if tags else 'video'}",
        f"{tags[0] if tags else 'topic'} explained",
        "documentary", "deep dive"
    ]
    return {
        "status": "success",
        "target_duration_range": f"{int(target_duration - 15)}s to {int(target_duration + 15)}s",
        "affinity_tags": list(set(tags + semantic_cluster)),
        "description_first_line": f"If you watched {competitor_title}, here is the missing piece of the puzzle.",
        "strategy": "Match topic vector and post within 72 hours of competitor surge for maximum Up-Next capture."
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build suggested feed hijacking package.")
    parser.add_argument("--title", "-t", type=str, default="How The Scam Happened", help="Competitor title")
    parser.add_argument("--duration", "-d", type=int, default=600, help="Competitor duration in seconds")
    parser.add_argument("--keywords", "-k", type=str, default="scam, investigation, money", help="Comma-separated keywords")
    args = parser.parse_args()
    print(json.dumps(build_suggested_package(args.title, args.duration, args.keywords), indent=2))
