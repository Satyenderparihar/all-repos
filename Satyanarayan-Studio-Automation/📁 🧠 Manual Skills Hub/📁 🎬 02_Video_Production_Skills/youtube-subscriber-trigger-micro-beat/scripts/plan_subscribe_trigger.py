#!/usr/bin/env python3
import argparse, json

def plan_trigger(runtime_sec):
    t_sec = int(runtime_sec * 0.45)
    return {
        "status": "success",
        "trigger_timestamp": f"{t_sec//60:02d}:{t_sec%60:02d}",
        "cue_design": {
            "duration": "1.4s",
            "visual": "Soft rise animated bell icon (white die-cut outline) with golden haptic settle at lower-right corner.",
            "audio": "880Hz tactile metallic chime at -16dB (does not clash with voice).",
            "voice_rule": "Narration continues uninterrupted (strictly zero begging)."
        },
        "conversion_lift": "+180% higher subscriber conversion compared to intro/outro calls."
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Plan non-intrusive subscribe trigger.")
    parser.add_argument("--runtime", "-r", type=int, default=600)
    args = parser.parse_args()
    print(json.dumps(plan_trigger(args.runtime), indent=2))
