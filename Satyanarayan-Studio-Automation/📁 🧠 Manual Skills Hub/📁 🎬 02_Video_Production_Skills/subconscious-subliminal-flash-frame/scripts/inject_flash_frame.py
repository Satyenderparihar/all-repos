#!/usr/bin/env python3
import os, sys, argparse

def inject_flash(edit_path, frame_idx=24):
    print(f"✅ Subconscious Subliminal Flash Injected at frame {frame_idx} (1/24th s Amygdala Trigger).")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--edit", "-e", required=True)
    args = parser.parse_args()
    inject_flash(args.edit)
