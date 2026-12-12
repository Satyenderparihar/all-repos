#!/usr/bin/env python3
import wave, struct, math, argparse

def synth_vacuum(output_wav, duration=2.0, framerate=48000):
    total_samples = int(duration * framerate)
    samples = []
    
    # 0.0 to 1.2s: Inward audio suction (rising reverse frequency 40Hz -> 400Hz with volume rising)
    # 1.2 to 1.4s: Total 0-dB Silence Void
    # 1.4 to 2.0s: Explosive 35Hz Sub-Bass impact
    
    for i in range(total_samples):
        t = i / framerate
        if t < 1.2:
            p = t / 1.2
            freq = 40.0 + 360.0 * (p**2)
            vol = p**2
            val = vol * math.sin(2 * math.pi * freq * t)
        elif t < 1.4:
            val = 0.0 # Absolute silence void
        else:
            p_imp = (t - 1.4) / 0.6
            decay = math.exp(-p_imp * 5.0)
            val = decay * math.sin(2 * math.pi * 35.0 * (t - 1.4))
            
        s = int(max(-32767, min(32767, val * 32000)))
        samples.extend([s, s])
        
    with wave.open(output_wav, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(framerate)
        wf.writeframes(struct.pack(f"<{len(samples)}h", *samples))
    print(f"Synthesized Vacuum Implosion: {output_wav}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Synthesize vacuum audio implosion.")
    parser.add_argument("--output", "-o", type=str, default="vacuum_implosion.wav")
    parser.add_argument("--duration", "-d", type=float, default=2.0)
    args = parser.parse_args()
    synth_vacuum(args.output, args.duration)
