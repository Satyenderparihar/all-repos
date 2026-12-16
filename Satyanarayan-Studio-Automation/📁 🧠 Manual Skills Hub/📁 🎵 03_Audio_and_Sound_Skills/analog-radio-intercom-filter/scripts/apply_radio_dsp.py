#!/usr/bin/env python3
import os, sys, wave, struct, math, argparse, random

def process_radio(input_wav, output_wav):
    with wave.open(input_wav, "rb") as wf:
        nchannels = wf.getnchannels()
        sampwidth = wf.getsampwidth()
        framerate = wf.getframerate()
        nframes = wf.getnframes()
        data = wf.readframes(nframes)
        
    samples = struct.unpack(f"<{nframes * nchannels}h", data)
    
    # Bandpass filter (simple IIR high-pass + low-pass) & bitcrush
    processed = []
    prev = 0.0
    for idx, s in enumerate(samples):
        # normalize
        val = s / 32768.0
        # bandpass lo-fi effect (high-pass filter)
        val = val - prev * 0.85
        prev = s / 32768.0
        # Lo-fi clipping
        val = max(-0.6, min(0.6, val * 1.8))
        # Add analog hiss
        hiss = (random.random() - 0.5) * 0.04
        val += hiss
        # Bitcrush resolution
        val = round(val * 16.0) / 16.0
        # Scale back to 16-bit
        out_s = int(max(-32767, min(32767, val * 30000)))
        processed.append(out_s)
        
    with wave.open(output_wav, "wb") as out_wf:
        out_wf.setnchannels(nchannels)
        out_wf.setsampwidth(2)
        out_wf.setframerate(framerate)
        out_wf.writeframes(struct.pack(f"<{len(processed)}h", *processed))
        
    print(f"Processed Radio Audio: {output_wav}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Process audio to walkie-talkie dispatch style.")
    parser.add_argument("--input", "-i", type=str, required=True)
    parser.add_argument("--output", "-o", type=str, default="radio_dispatch.wav")
    args = parser.parse_args()
    if os.path.exists(args.input):
        process_radio(args.input, args.output)
    else:
        print(f"Input file not found: {args.input}")
