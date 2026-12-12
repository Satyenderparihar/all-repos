#!/usr/bin/env python3
import wave, struct, math, argparse, os

def modulate_audio(input_wav, output_wav):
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
        # First 40% is whisper (low gain, high frequency presence), then dynamic crescendo
        if t < 0.4:
            gain = 0.45
        else:
            # crescendo from 0.45 to 1.3
            gain = 0.45 + 0.85 * ((t - 0.4) / 0.6)**2
            
        out_s = int(max(-32767, min(32767, s * gain)))
        processed.append(out_s)
        
    with wave.open(output_wav, "wb") as out_wf:
        out_wf.setnchannels(nchannels)
        out_wf.setsampwidth(2)
        out_wf.setframerate(framerate)
        out_wf.writeframes(struct.pack(f"<{len(processed)}h", *processed))
    print(f"Modulated: {output_wav}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Modulate audio whisper to crescendo.")
    parser.add_argument("--input", "-i", type=str, required=True)
    parser.add_argument("--output", "-o", type=str, default="crescendo.wav")
    args = parser.parse_args()
    if os.path.exists(args.input):
        modulate_audio(args.input, args.output)
    else:
        print(f"File not found: {args.input}")
