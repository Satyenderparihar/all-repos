#!/usr/bin/env python3
import argparse, json

def enhance_prompt(raw_prompt):
    optics = "Shot on ARRI Alexa 65, 85mm f/1.2 shallow depth of field, creamy background bokeh, subtle film grain, volumetric god-rays, warm rim lighting, 8k crisp details, zero AI distortion."
    return {
        "status": "success",
        "original_prompt": raw_prompt,
        "enhanced_prompt": f"{raw_prompt}, {optics}"
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Inject cinematic lens optics into prompt.")
    parser.add_argument("--prompt", "-p", type=str, default="Detective inspecting secret files in dark office")
    args = parser.parse_args()
    print(json.dumps(enhance_prompt(args.prompt), indent=2))
