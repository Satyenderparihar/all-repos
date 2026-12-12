#!/usr/bin/env python3
import wave, struct, math, argparse, os

def pan_whisper(input_wav, output_wav):
    with wave.open(input_wav, "rb") as wf:
        nchannels = wf.getnchannels()
        sampwidth = wf.getsampwidth()
        framerate = wf.getframerate()
        nframes = wf.getnframes()
        data = wf.readframes(nframes)
        
    raw_samples = struct.unpack(f"<{nframes * nchannels}h", data)
    
    # Generate stereo panned output
    out_samples = []
    total = len(raw_samples) // nchannels
    for i in range(total):
        t = i / max(1, total)
        # Pan angle moves from -90 deg (left) to +90 deg (right)
        angle = (t - 0.5) * math.pi
        gain_left = math.cos((angle + math.pi/2) / 2)
        gain_right = math.sin((angle + math.pi/2) / 2)
        
        mono_s = raw_samples[i * nchannels]
        left_s = int(max(-32767, min(32767, mono_s * gain_left)))
        right_s = int(max(-32767, min(32767, mono_s * gain_right)))
        out_samples.extend([left_s, right_s])
        
    with wave.open(output_wav, "wb") as out_wf:
        out_wf.setnchannels(2) # Stereo
        out_wf.setsampwidth(2)
        out_wf.setframerate(framerate)
        out_wf.writeframes(struct.pack(f"<{len(out_samples)}h", *out_samples))
    print(f"Panned Binaural Audio: {output_wav}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pan whisper binaurally.")
    parser.add_argument("--input", "-i", type=str, required=True)
    parser.add_argument("--output", "-o", type=str, default="binaural_pan.wav")
    args = parser.parse_args()
    if os.path.exists(args.input):
        pan_whisper(args.input, args.output)
    else:
        print(f"File not found: {args.input}")
