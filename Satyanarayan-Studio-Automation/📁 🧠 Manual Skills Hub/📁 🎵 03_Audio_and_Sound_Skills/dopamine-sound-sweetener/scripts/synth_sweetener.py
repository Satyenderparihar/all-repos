#!/usr/bin/env python3
"""
scripts/synth_sweetener.py — Tactile ASMR & Micro-Acoustic Sweetener Engine
Part of Satyanarayan Studio: dopamine-sound-sweetener

Procedurally synthesizes high-definition tactile Foley sweeteners (mechanical keyboard click,
camera shutter, crisp paper rustle, metallic coin clink, deep 808 sub-bass drop)
using pure mathematical wave synthesis with NumPy. Broadcast-grade 48kHz stereo WAV.
"""

import os
import sys
import math
import wave
import argparse
import numpy as np

SAMPLE_RATE = 48000

def synth_mechanical_click():
    """Crisp high-tactile mechanical switch 'thock' (0.09s)."""
    dur = 0.09
    total_samples = int(SAMPLE_RATE * dur)
    t = np.linspace(0, dur, total_samples, endpoint=False)
    
    # Transient snap (3400 Hz)
    click = np.sin(2.0 * np.pi * 3400.0 * t) * np.exp(-t * 120.0)
    # Warm bottom housing thock (280 Hz)
    thock = np.sin(2.0 * np.pi * 280.0 * t) * np.exp(-t * 45.0)
    
    audio = click * 0.75 + thock * 0.65
    return normalize_audio(audio)

def synth_camera_shutter():
    """Vintage mechanical leaf shutter click + spring rebound (0.16s)."""
    dur = 0.16
    total_samples = int(SAMPLE_RATE * dur)
    t = np.linspace(0, dur, total_samples, endpoint=False)
    audio = np.zeros(total_samples, dtype=np.float32)
    
    # Click 1: Curtain open (at t=0.01)
    len1 = int(SAMPLE_RATE * 0.04)
    t1 = np.linspace(0, 0.04, len1, endpoint=False)
    audio[int(SAMPLE_RATE * 0.01):int(SAMPLE_RATE * 0.01) + len1] += np.sin(2.0 * np.pi * 2400.0 * t1) * np.exp(-t1 * 140.0)
    
    # Click 2: Curtain close (at t=0.065)
    len2 = int(SAMPLE_RATE * 0.05)
    t2 = np.linspace(0, 0.05, len2, endpoint=False)
    audio[int(SAMPLE_RATE * 0.065):int(SAMPLE_RATE * 0.065) + len2] += np.sin(2.0 * np.pi * 1850.0 * t2) * np.exp(-t2 * 110.0) * 0.85
    
    return normalize_audio(audio)

def synth_crisp_paper():
    """Crisp textured paper sheet rustle / flip (0.28s)."""
    dur = 0.28
    total_samples = int(SAMPLE_RATE * dur)
    t = np.linspace(0, dur, total_samples, endpoint=False)
    
    # Filtered shaped noise bursts
    noise = np.random.uniform(-1.0, 1.0, total_samples).astype(np.float32)
    # Modulation envelope: 3 rapid micro-crinkles
    mod = (np.sin(2.0 * np.pi * 12.0 * t) ** 2) * (t / dur) * (1.0 - t / dur) ** 1.5
    audio = noise * mod
    
    # Smooth low-pass approximation
    audio = np.convolve(audio, np.ones(8) / 8.0, mode='same')
    return normalize_audio(audio)

def synth_deep_808_drop():
    """Cinematic sub-bass 808 drop pitch-sweeping from 88Hz down to 34Hz (0.95s)."""
    dur = 0.95
    total_samples = int(SAMPLE_RATE * dur)
    t = np.linspace(0, dur, total_samples, endpoint=False)
    
    # Exponential frequency glide
    freq = 34.0 + 54.0 * np.exp(-t * 3.8)
    inst_phase = np.cumsum(2.0 * np.pi * freq / SAMPLE_RATE)
    
    # Sine wave with gentle saturation harmonics
    sine = np.sin(inst_phase)
    saturated = np.tanh(sine * 1.4)
    decay = np.exp(-t * 2.2)
    audio = saturated * decay
    return normalize_audio(audio)

def synth_metallic_clink():
    """High-resonance coin / metal ring (0.42s)."""
    dur = 0.42
    total_samples = int(SAMPLE_RATE * dur)
    t = np.linspace(0, dur, total_samples, endpoint=False)
    
    ring1 = np.sin(2.0 * np.pi * 2850.0 * t) * np.exp(-t * 14.0)
    ring2 = np.sin(2.0 * np.pi * 4220.0 * t) * np.exp(-t * 18.0) * 0.6
    audio = ring1 + ring2
    return normalize_audio(audio)

def normalize_audio(audio, volume=0.88):
    max_val = np.max(np.abs(audio))
    if max_val > 1e-4:
        audio = (audio / max_val) * volume
    return audio

def save_wav(audio_data, output_path):
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    audio_16 = np.clip(audio_data * 32767.0, -32768, 32767).astype(np.int16)
    
    # Stereo duplicate
    stereo_interleaved = np.empty((len(audio_16) * 2,), dtype=np.int16)
    stereo_interleaved[0::2] = audio_16
    stereo_interleaved[1::2] = audio_16
    
    with wave.open(output_path, 'wb') as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(stereo_interleaved.tobytes())
    return output_path

def main():
    parser = argparse.ArgumentParser(description="Tactile ASMR Sound Sweetener Synthesizer")
    parser.add_argument("--preset", "-p", choices=["mechanical_click", "camera_shutter", "crisp_paper", "deep_808_drop", "metallic_clink"],
                        default="mechanical_click", help="Sound sweetener preset")
    parser.add_argument("--output", "-o", required=True, help="Path to output WAV file")
    args = parser.parse_args()
    
    print(f"\n[Sound-Sweetener] Synthesizing '{args.preset}' to {args.output}...")
    
    if args.preset == "mechanical_click":
        data = synth_mechanical_click()
    elif args.preset == "camera_shutter":
        data = synth_camera_shutter()
    elif args.preset == "crisp_paper":
        data = synth_crisp_paper()
    elif args.preset == "deep_808_drop":
        data = synth_deep_808_drop()
    elif args.preset == "metallic_clink":
        data = synth_metallic_clink()
        
    save_wav(data, args.output)
    print(f"✅ Sweetener Ready: {args.output} ({os.path.getsize(args.output) / 1024:.1f} KB)\n")

if __name__ == "__main__":
    main()
