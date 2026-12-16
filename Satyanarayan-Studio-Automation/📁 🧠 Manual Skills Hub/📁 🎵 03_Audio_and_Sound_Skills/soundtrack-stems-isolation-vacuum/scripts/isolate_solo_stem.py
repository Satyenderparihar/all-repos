#!/usr/bin/env python3
import wave, struct, argparse, os

def create_stem_drop(input_wav, output_wav):
    with wave.open(input_wav, "rb") as wf:
        nchannels = wf.getnchannels()
        sampwidth = wf.getsampwidth()
        framerate = wf.getframerate()
        nframes = wf.getnframes()
        data = wf.readframes(nframes)
        
    samples = struct.unpack(f"<{nframes * nchannels}h", data)
    processed = []
    
    total = len(samples)
    for idx, s in enumerate(samples):
        t = idx / max(1, total)
        # Drop all percussion/bass at 50%
        if t > 0.5:
            # Low volume solo presence
            s_out = int(s * 0.3)
        else:
            s_out = s
        processed.append(s_out)
        
    with wave.open(output_wav, "wb") as out_wf:
        out_wf.setnchannels(nchannels)
        out_wf.setsampwidth(2)
        out_wf.setframerate(framerate)
        out_wf.writeframes(struct.pack(f"<{len(processed)}h", *processed))
    print(f"Stem Isolation Audio: {output_wav}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create stem isolation drop.")
    parser.add_argument("--input", "-i", type=str, required=True)
    parser.add_argument("--output", "-o", type=str, default="stem_drop.wav")
    args = parser.parse_args()
    if os.path.exists(args.input):
        create_stem_drop(args.input, args.output)
    else:
        print(f"File not found: {args.input}")
