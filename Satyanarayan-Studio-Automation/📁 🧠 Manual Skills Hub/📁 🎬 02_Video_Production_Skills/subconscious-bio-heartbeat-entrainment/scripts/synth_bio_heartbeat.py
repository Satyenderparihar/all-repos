#!/usr/bin/env python3
import os, sys, wave, argparse
import numpy as np

def synth_bio_heartbeat(output_wav, duration=3.0):
    os.makedirs(os.path.dirname(os.path.abspath(output_wav)), exist_ok=True)
    sr = 48000
    n = int(duration * sr)
    t = np.linspace(0, duration, n, endpoint=False)
    # Accelerating sub-thump from 60 to 110 BPM
    pulse = np.sin(2 * np.pi * 55.0 * t) * (np.sin(2 * np.pi * (1.0 + t) * t)**4) * 0.8
    audio_16 = (np.clip(pulse, -1, 1) * 32767).astype(np.int16)
    stereo = np.empty((len(audio_16)*2,), dtype=np.int16)
    stereo[0::2] = audio_16
    stereo[1::2] = audio_16
    with wave.open(output_wav, 'wb') as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(stereo.tobytes())
    print(f"✅ Subconscious Bio-Heartbeat Entrainment Synthesized: {output_wav}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    synth_bio_heartbeat(args.output)
