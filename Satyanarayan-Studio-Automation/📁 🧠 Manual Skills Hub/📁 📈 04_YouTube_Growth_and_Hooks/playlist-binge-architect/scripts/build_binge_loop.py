#!/usr/bin/env python3
import os, sys, json, argparse

def build_binge_loop(video_a, video_b, video_c, output_json):
    os.makedirs(os.path.dirname(os.path.abspath(output_json)), exist_ok=True)
    loop = {
        "strategy": "3-Video Triangle Curiosity Loop",
        "node_1": {"video": video_a, "outro_hook": f"The hidden origin connects to: {video_b}"},
        "node_2": {"video": video_b, "outro_hook": f"The psychological weapon connects to: {video_c}"},
        "node_3": {"video": video_c, "outro_hook": f"The final loop circles back to: {video_a}"}
    }
    with open(output_json, 'w', encoding='utf-8') as f:
        json.dump(loop, f, indent=2, ensure_ascii=False)
    print(f"✅ Binge Loop Architecture Saved: {output_json}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", required=True)
    parser.add_argument("--b", required=True)
    parser.add_argument("--c", required=True)
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    build_binge_loop(args.a, args.b, args.c, args.output)
