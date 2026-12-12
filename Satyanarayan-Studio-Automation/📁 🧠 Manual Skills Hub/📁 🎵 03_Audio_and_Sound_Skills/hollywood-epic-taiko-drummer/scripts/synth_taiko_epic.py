#!/usr/bin/env python3
import os, sys, wave, argparse
import numpy as np

def synth_taiko(output_wav, duration=2.0):
    os.makedirs(os.path.dirname(os.path.abspath(output_wav)), exist_ok=True)
    sr = 48000
    n = int(duration * sr)
    t = np.linspace(0, duration, n, endpoint=False)
    # 48Hz deep Taiko membrane thump with exponential decay
    thump = np.sin(2 * np.pi * 48.0 * t) * np.exp(-t * 8.0)
    # Brass horn harmonics (96Hz + 192Hz)
    brass = (np.sin(2 * np.pi * 96.0 * t) + 0.5 * np.sin(2 * np.pi * 192.0 * t)) * np.exp(-t * 3.5)
    audio = np.clip(thump * 0.7 + brass * 0.4, -1, 1)
    
    audio_16 = (audio * 32767).astype(np.int16)
    stereo = np.empty((len(audio_16)*2,), dtype=np.int16)
    stereo[0::2] = audio_16
    stereo[1::2] = audio_16
    with wave.open(output_wav, 'wb') as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(stereo.tobytes())
    print(f"✅ Hollywood Taiko & Brass Hit Synthesized: {output_wav}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    synth_taiko(args.output)
