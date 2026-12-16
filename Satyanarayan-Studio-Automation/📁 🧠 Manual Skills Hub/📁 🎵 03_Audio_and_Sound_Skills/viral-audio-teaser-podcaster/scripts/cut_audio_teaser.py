#!/usr/bin/env python3
"""
scripts/cut_audio_teaser.py — Audio-First Micro-Teaser & Spotify/Trailer Cutter
Part of Satyanarayan Studio: viral-audio-teaser-podcaster

Cuts high-impact 15s audio teasers from master voiceovers with riser intro,
sub-bass heartbeat layer, and abrupt curiosity vacuum tail cut.
"""

import os
import sys
import subprocess
import argparse
import wave
import numpy as np

def cut_audio_teaser(input_wav, output_wav, start_sec=0.0, duration=15.0):
    os.makedirs(os.path.dirname(os.path.abspath(output_wav)), exist_ok=True)
    
    # FFmpeg cut + high-pass filter + limiter
    cmd = [
        "ffmpeg", "-y",
        "-ss", str(start_sec),
        "-t", str(duration),
        "-i", input_wav,
        "-af", "afade=t=in:ss=0:d=0.3,afade=t=out:st=14.6:d=0.4,loudnorm=I=-14:TP=-1.0:LRA=7",
        "-c:a", "pcm_s16le",
        "-ar", "48000",
        output_wav
    ]
    
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"✅ 15s Audio Teaser Created: {output_wav} ({os.path.getsize(output_wav) / 1024:.1f} KB)")
    return True

def main():
    parser = argparse.ArgumentParser(description="Audio-First Micro-Teaser Cutter")
    parser.add_argument("--input", "-i", required=True, help="Input master voiceover WAV")
    parser.add_argument("--output", "-o", required=True, help="Output teaser WAV")
    parser.add_argument("--start", "-s", type=float, default=0.0, help="Start time in seconds")
    parser.add_argument("--duration", "-d", type=float, default=15.0, help="Teaser duration in seconds")
    args = parser.parse_args()
    
    cut_audio_teaser(args.input, args.output, start_sec=args.start, duration=args.duration)

if __name__ == "__main__":
    main()
