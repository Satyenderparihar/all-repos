#!/usr/bin/env python3
import argparse, json

def craft_bridge(next_video_topic):
    return {
        "status": "success",
        "last_20s_narration": f"And if you think this investigation was shocking, wait until you see how this second scandal unfolded... Click the video on your screen right now to see the full story.",
        "visual_elements": [
            "Animated red/white pointing arrow cued at -00:15",
            "Pulsing 16:9 End-Screen bounding box overlay at coordinates (1280, 540)",
            "Strictly zero goodbye phrases (No 'Thanks for watching', no outro roll)"
        ],
        "channel_session_time_multiplier": "2.4x"
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Craft YouTube end-screen bridge.")
    parser.add_argument("--next", "-n", type=str, default="The Offshore Money Trail")
    args = parser.parse_args()
    print(json.dumps(craft_bridge(args.next), indent=2))
