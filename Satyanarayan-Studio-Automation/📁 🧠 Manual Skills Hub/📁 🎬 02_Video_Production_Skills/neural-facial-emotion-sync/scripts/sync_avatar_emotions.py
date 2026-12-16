#!/usr/bin/env python3
import os, sys, json, argparse

def sync_emotions(lines):
    emotions = []
    for l in lines:
        if any(w in l for w in ["धोखा", "स्कैम", "झूठ", "trap"]):
            emotions.append({"line": l, "expression": "shocked_eyebrow_raise"})
        elif any(w in l for w in ["रहस्य", "सच", "secret"]):
            emotions.append({"line": l, "expression": "investigator_smirk"})
        else:
            emotions.append({"line": l, "expression": "neutral_explainer"})
    print(f"✅ Synchronized {len(emotions)} avatar expressions to sentiment.")
    return emotions

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--lines", "-l", nargs="+", default=["यह एक बड़ा झूठ था", "लेकिन इसका असली सच क्या है?"])
    args = parser.parse_args()
    sync_emotions(args.lines)
