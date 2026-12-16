#!/usr/bin/env python3
import os, sys, wave, argparse
import numpy as np

def pan_audio(input_wav, output_wav, pan_left_to_right=True):
    os.makedirs(os.path.dirname(os.path.abspath(output_wav)), exist_ok=True)
    with wave.open(input_wav, 'rb') as wf:
        n_frames = wf.getnframes()
        sr = wf.getframerate()
        raw = wf.readframes(n_frames)
    samples = np.frombuffer(raw, dtype=np.int16)
    if len(samples) % 2 == 0:
        left = samples[0::2].astype(np.float32)
    else:
        left = samples.astype(np.float32)
        
    t = np.linspace(0, 1, len(left))
    pan_l = 1.0 - t if pan_left_to_right else t
    pan_r = t if pan_left_to_right else 1.0 - t
    out_l = (left * pan_l).astype(np.int16)
    out_r = (left * pan_r).astype(np.int16)
    inter = np.empty((len(out_l)*2,), dtype=np.int16)
    inter[0::2] = out_l
    inter[1::2] = out_r
    with wave.open(output_wav, 'wb') as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(inter.tobytes())
    print(f"✅ Spatial 3D Audio Panning Applied: {output_wav}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", "-i", required=True)
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    pan_audio(args.input, args.output)
