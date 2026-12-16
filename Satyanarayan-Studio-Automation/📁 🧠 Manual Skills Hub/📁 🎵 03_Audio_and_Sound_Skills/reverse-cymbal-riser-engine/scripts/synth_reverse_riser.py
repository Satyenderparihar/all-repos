#!/usr/bin/env python3
import os, sys, wave, argparse
import numpy as np

def synth_reverse_riser(output_wav, duration=1.2):
    os.makedirs(os.path.dirname(os.path.abspath(output_wav)), exist_ok=True)
    sr = 48000
    n = int(duration * sr)
    t = np.linspace(0, duration, n, endpoint=False)
    # Reverse exponential rise of high-frequency white noise + sine sweep
    noise = np.random.uniform(-1, 1, n).astype(np.float32)
    env = (t / duration) ** 3.0
    freq = 200.0 + 3200.0 * (t / duration) ** 2.0
    sine = np.sin(np.cumsum(2 * np.pi * freq / sr))
    audio = (noise * 0.4 + sine * 0.6) * env * 0.85
    
    audio_16 = np.clip(audio * 32767, -32768, 32767).astype(np.int16)
    stereo = np.empty((len(audio_16)*2,), dtype=np.int16)
    stereo[0::2] = audio_16
    stereo[1::2] = audio_16
    
    with wave.open(output_wav, 'wb') as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(stereo.tobytes())
    print(f"✅ Reverse Cymbal Riser Synthesized: {output_wav}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    parser.add_argument("--duration", "-d", type=float, default=1.2)
    args = parser.parse_args()
    synth_reverse_riser(args.output, args.duration)
