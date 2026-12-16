#!/usr/bin/env python3
import os, sys, subprocess, argparse

def apply_speed_ramp(input_video, output_video, mode="fast_slow_fast"):
    os.makedirs(os.path.dirname(os.path.abspath(output_video)), exist_ok=True)
    # FFmpeg setpts non-linear speed ramp
    if mode == "fast_slow_fast":
        filter_str = "setpts='if(lt(T,0.6),0.4*PTS,if(lt(T,1.8),1.6*PTS,0.5*PTS))'"
    elif mode == "slow_to_whip":
        filter_str = "setpts='if(lt(T,1.2),1.8*PTS,0.3*PTS)'"
    else:
        filter_str = "setpts='0.6*PTS'"
        
    cmd = ["ffmpeg", "-y", "-i", input_video, "-vf", filter_str, "-c:a", "copy", output_video]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"✅ Speed Ramp ({mode}) Applied: {output_video}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", "-i", required=True)
    parser.add_argument("--output", "-o", required=True)
    parser.add_argument("--mode", "-m", default="fast_slow_fast")
    args = parser.parse_args()
    apply_speed_ramp(args.input, args.output, args.mode)
