#!/usr/bin/env python3
import argparse, json

def craft_poll(topic):
    return {
        "status": "success",
        "poll_question": f"Which entity do you think is ACTUALLY responsible for the {topic} crisis?",
        "options": [
            "Option A: Central Bank Policies (42%)",
            "Option B: Wall Street Speculators (31%)",
            "Option C: Tech Monopolies (18%)",
            "Option D: Reveal in today's documentary (9%)"
        ],
        "launch_schedule": "Post 6 hours before video launch to prime the algorithm feed."
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Craft community tab poll.")
    parser.add_argument("--topic", "-t", type=str, default="Global Inflation")
    args = parser.parse_args()
    print(json.dumps(craft_poll(args.topic), indent=2))
