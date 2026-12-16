#!/usr/bin/env python3
import os, sys, json, argparse

def anchor_gaze(scene_a_coords, scene_b_coords):
    # Calculates Euclidean distance between focal points
    dx = scene_b_coords[0] - scene_a_coords[0]
    dy = scene_b_coords[1] - scene_a_coords[1]
    dist = (dx**2 + dy**2)**0.5
    status = "OPTIMAL GAZE LOCK" if dist < 180 else "GAZE SHIFT DETECTED (Add directional whip)"
    print(f"✅ Gaze Continuity: {status} (Distance: {dist:.1f}px)")
    return {"distance": dist, "status": status}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", nargs=2, type=int, default=[960, 540])
    parser.add_argument("--b", nargs=2, type=int, default=[980, 560])
    args = parser.parse_args()
    anchor_gaze(args.a, args.b)
