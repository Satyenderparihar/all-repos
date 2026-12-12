#!/usr/bin/env python3
import wave, struct, random, math, argparse

def synth_vinyl(output_wav, duration=3.0, framerate=48000):
    total_samples = int(duration * framerate)
    samples = []
    
    for i in range(total_samples):
        t = i / framerate
        # Analog hiss
        hiss = (random.random() - 0.5) * 0.02
        # Vinyl dust click every ~0.4s
        click = 0.0
        if random.random() < 0.0008:
            click = (random.random() - 0.5) * 0.65
        # Low frequency turntable motor hum 33 RPM (0.55 Hz)
        hum = 0.015 * math.sin(2 * math.pi * 0.55 * t)
        
        val = hiss + click + hum
        s = int(max(-32767, min(32767, val * 32767)))
        samples.extend([s, s])
        
    with wave.open(output_wav, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(framerate)
        wf.writeframes(struct.pack(f"<{len(samples)}h", *samples))
    print(f"Synthesized Vinyl: {output_wav}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Synthesize vinyl crackle.")
    parser.add_argument("--output", "-o", type=str, default="vinyl_crackle.wav")
    parser.add_argument("--duration", "-d", type=float, default=3.0)
    args = parser.parse_args()
    synth_vinyl(args.output, args.duration)
