#!/usr/bin/env python3
"""
scripts/synth_binaural.py — Christopher Nolan Shepard Tone & Binaural Tension Synthesizer
Part of Satyanarayan Studio: binaural-neuro-sound-engine

Procedurally generates continuous rising Shepard Tones, 14Hz Beta suspense beats,
and accelerating cinematic heartbeats using pure mathematical wave synthesis with NumPy.
Broadcast-ready 16-bit 48kHz stereo WAV output.
"""

import os
import sys
import math
import wave
import struct
import argparse
import numpy as np

SAMPLE_RATE = 48000

def synthesize_shepard_tone(duration=20.0, period=6.0, num_octaves=9, base_freq=32.7, volume=0.75):
    """
    Synthesizes an infinite ascending Shepard Tone illusion.
    Uses 9 octave-spaced sine waves with raised-cosine Gaussian spectral envelopes.
    """
    total_samples = int(SAMPLE_RATE * duration)
    t = np.linspace(0, duration, total_samples, endpoint=False)
    
    left_channel = np.zeros(total_samples, dtype=np.float32)
    right_channel = np.zeros(total_samples, dtype=np.float32)
    
    dt = 1.0 / SAMPLE_RATE
    ln2_over_period = math.log(2.0) / period
    
    for k in range(num_octaves):
        # Position in scale cycle [0, num_octaves)
        pos = (k + t / period) % num_octaves
        
        # Smooth raised-cosine bell envelope (0 at edges, 1.0 at center)
        env = 0.5 - 0.5 * np.cos(2.0 * np.pi * pos / num_octaves)
        # Extra taper at extreme low/high bounds
        env = env ** 1.3
        
        # Frequency trajectory
        freq = base_freq * (2.0 ** pos)
        
        # Exact phase integration to guarantee zero clicks
        inst_phase = np.cumsum(2.0 * np.pi * freq * dt)
        
        # Left channel
        tone_l = env * np.sin(inst_phase)
        # Right channel (subtle 3D stereo phase offset for binaural depth)
        tone_r = env * np.sin(inst_phase + 0.35 * np.sin(2.0 * np.pi * 0.1 * t))
        
        left_channel += tone_l
        right_channel += tone_r
        
    # Normalize and scale
    max_val = max(np.max(np.abs(left_channel)), np.max(np.abs(right_channel)), 1e-4)
    left_channel = (left_channel / max_val) * volume
    right_channel = (right_channel / max_val) * volume
    
    # Smooth head & tail fade (0.4s) to avoid click on entrance/exit
    fade_len = int(SAMPLE_RATE * 0.4)
    fade_in = np.linspace(0.0, 1.0, fade_len)
    fade_out = np.linspace(1.0, 0.0, fade_len)
    left_channel[:fade_len] *= fade_in
    right_channel[:fade_len] *= fade_in
    left_channel[-fade_len:] *= fade_out
    right_channel[-fade_len:] *= fade_out
    
    return left_channel, right_channel

def synthesize_binaural_beat(duration=20.0, carrier=216.0, beat_freq=14.0, volume=0.70):
    """
    Synthesizes true stereo binaural beats.
    Left Ear: Carrier - Beat/2
    Right Ear: Carrier + Beat/2
    Default: 14Hz Beta differential (induces heightened alertness, suspense, focus).
    """
    total_samples = int(SAMPLE_RATE * duration)
    t = np.linspace(0, duration, total_samples, endpoint=False)
    
    f_left = carrier - (beat_freq / 2.0)
    f_right = carrier + (beat_freq / 2.0)
    
    # Pure carrier tones
    left = np.sin(2.0 * np.pi * f_left * t)
    right = np.sin(2.0 * np.pi * f_right * t)
    
    # Add warm 40Hz gamma sub-hum (-14dB) for visceral cinematic bass presence
    sub_hum = 0.20 * np.sin(2.0 * np.pi * 42.0 * t)
    left += sub_hum
    right += sub_hum
    
    # Normalize
    max_val = max(np.max(np.abs(left)), np.max(np.abs(right)), 1e-4)
    left = (left / max_val) * volume
    right = (right / max_val) * volume
    
    fade_len = int(SAMPLE_RATE * 0.5)
    fade_in = np.linspace(0.0, 1.0, fade_len)
    fade_out = np.linspace(1.0, 0.0, fade_len)
    left[:fade_len] *= fade_in
    right[:fade_len] *= fade_in
    left[-fade_len:] *= fade_out
    right[-fade_len:] *= fade_out
    
    return left, right

def synthesize_cinematic_heartbeat(duration=20.0, start_bpm=64.0, end_bpm=108.0, volume=0.85):
    """
    Synthesizes an accelerating organic cinematic heartbeat (sub-bass 'lub-dub' double thumps).
    """
    total_samples = int(SAMPLE_RATE * duration)
    audio = np.zeros(total_samples, dtype=np.float32)
    
    cur_time = 0.4
    while cur_time < duration - 0.5:
        progress = cur_time / duration
        cur_bpm = start_bpm + (end_bpm - start_bpm) * (progress ** 1.2)
        beat_interval = 60.0 / cur_bpm
        
        # Lub (1st thump: 52Hz)
        idx_lub = int(cur_time * SAMPLE_RATE)
        len_lub = int(SAMPLE_RATE * 0.12)
        if idx_lub + len_lub < total_samples:
            t_lub = np.linspace(0, 0.12, len_lub, endpoint=False)
            decay_lub = np.exp(-t_lub * 32.0)
            thump_lub = np.sin(2.0 * np.pi * 52.0 * t_lub) * decay_lub * 0.9
            audio[idx_lub:idx_lub + len_lub] += thump_lub
            
        # Dub (2nd thump: 66Hz, 0.14s later)
        dub_time = cur_time + 0.14
        idx_dub = int(dub_time * SAMPLE_RATE)
        len_dub = int(SAMPLE_RATE * 0.10)
        if idx_dub + len_dub < total_samples:
            t_dub = np.linspace(0, 0.10, len_dub, endpoint=False)
            decay_dub = np.exp(-t_dub * 36.0)
            thump_dub = np.sin(2.0 * np.pi * 66.0 * t_dub) * decay_dub * 0.75
            audio[idx_dub:idx_dub + len_dub] += thump_dub
            
        cur_time += beat_interval
        
    audio = np.clip(audio * volume, -1.0, 1.0)
    return audio, audio # Mono center in stereo field

def save_wav_stereo(left, right, output_path):
    """Saves stereo float arrays to 16-bit 48kHz WAV file."""
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    
    # Interleave left and right
    left_16 = np.clip(left * 32767.0, -32768, 32767).astype(np.int16)
    right_16 = np.clip(right * 32767.0, -32768, 32767).astype(np.int16)
    
    interleaved = np.empty((len(left_16) + len(right_16),), dtype=np.int16)
    interleaved[0::2] = left_16
    interleaved[1::2] = right_16
    
    with wave.open(output_path, 'wb') as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(interleaved.tobytes())
        
    return output_path

def main():
    parser = argparse.ArgumentParser(description="Christopher Nolan Shepard Tone & Binaural Synthesizer")
    parser.add_argument("--type", "-t", choices=["shepard", "beta", "heartbeat", "hybrid"], default="shepard",
                        help="Acoustic tension engine preset")
    parser.add_argument("--duration", "-d", type=float, default=20.0, help="Duration in seconds (e.g. 15.0)")
    parser.add_argument("--output", "-o", required=True, help="Path to output WAV file")
    parser.add_argument("--volume", "-v", type=float, default=0.75, help="Peak volume [0.0 - 1.0]")
    parser.add_argument("--bpm_start", type=float, default=65.0, help="Starting BPM for heartbeat")
    parser.add_argument("--bpm_end", type=float, default=112.0, help="Climax BPM for heartbeat")
    args = parser.parse_args()
    
    print(f"\n[Binaural-Neuro-Sound] Synthesizing '{args.type}' tension bed ({args.duration}s at 48kHz stereo)...")
    
    if args.type == "shepard":
        left, right = synthesize_shepard_tone(duration=args.duration, volume=args.volume)
    elif args.type == "beta":
        left, right = synthesize_binaural_beat(duration=args.duration, beat_freq=14.0, volume=args.volume)
    elif args.type == "heartbeat":
        left, right = synthesize_cinematic_heartbeat(duration=args.duration, start_bpm=args.bpm_start, end_bpm=args.bpm_end, volume=args.volume)
    elif args.type == "hybrid":
        # Master Nolan Climax: Shepard Tone + 14Hz Binaural Bed + Accelerating Heartbeat
        s_l, s_r = synthesize_shepard_tone(duration=args.duration, volume=0.55)
        b_l, b_r = synthesize_binaural_beat(duration=args.duration, beat_freq=14.0, volume=0.40)
        h_l, h_r = synthesize_cinematic_heartbeat(duration=args.duration, start_bpm=args.bpm_start, end_bpm=args.bpm_end, volume=0.60)
        left = np.clip(s_l + b_l + h_l, -1.0, 1.0) * args.volume
        right = np.clip(s_r + b_r + h_r, -1.0, 1.0) * args.volume
        
    save_wav_stereo(left, right, args.output)
    
    file_size_kb = os.path.getsize(args.output) / 1024.0
    print("=" * 65)
    print("  🎧 BINAURAL NEURO SOUND ENGINE // ACOUSTIC TENSION COMPLETE")
    print("=" * 65)
    print(f"  • Preset:    {args.type.upper()}")
    print(f"  • Duration:  {args.duration}s ({int(SAMPLE_RATE * args.duration)} samples)")
    print(f"  • Format:    Stereo 16-bit PCM @ {SAMPLE_RATE} Hz")
    print(f"  • Size:      {file_size_kb:.1f} KB")
    print(f"  • Output:    {args.output}")
    print("=" * 65 + "\n")

if __name__ == "__main__":
    main()
