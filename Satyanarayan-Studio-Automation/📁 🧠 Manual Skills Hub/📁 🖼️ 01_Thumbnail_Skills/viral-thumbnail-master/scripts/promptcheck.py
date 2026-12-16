#!/usr/bin/env python3
"""Lint an AI thumbnail prompt against the simple-prompt rule (v3).

Usage:
  python3 scripts/promptcheck.py "your prompt text"
  python3 scripts/promptcheck.py --file prompt.txt
Exit code 0 = no WARN, 1 = at least one WARN.
"""
import argparse
import re
import sys

FILLER = [
    "masterpiece", "8k", "4k", "ultra detailed", "ultra-detailed", "hyper detailed",
    "hyper-detailed", "hyperrealistic", "hyper-realistic", "award-winning", "award winning",
    "trending on artstation", "best quality", "highly detailed", "intricate details",
    "unreal engine", "octane render",
]
OBJECT_WORDS = [
    "stack", "pile", "car", "yacht", "phone", "chart", "trophy", "cash", "notes", "diamond",
    "receipt", "mansion", "box", "chest", "watch", "laptop", "crown", "sword", "key", "bag",
]


def check(prompt: str):
    warns, oks = [], []
    text = prompt.strip()
    low = text.lower()
    words = re.findall(r"[A-Za-z0-9'$%-]+", text)
    n = len(words)

    if n < 25:
        warns.append(f"too short ({n} words): add the 5 slots (who, stake object, background, colors, safety line)")
    elif n > 70:
        warns.append(f"too long ({n} words): cut to 40-60, keep one idea")
    elif n > 60:
        warns.append(f"slightly long ({n} words): trim to 60 or less")
    else:
        oks.append(f"length ok ({n} words)")

    found = [f for f in FILLER if f in low]
    if found:
        warns.append("filler words add nothing, remove: " + ", ".join(found))
    else:
        oks.append("no filler words")

    if "16:9" not in low:
        warns.append("missing '16:9'")
    else:
        oks.append("16:9 present")

    if not re.search(r"no text|without text|no words", low):
        warns.append("missing 'no text' (add text afterwards so spelling stays clean)")
    else:
        oks.append("'no text' present")

    if not re.search(r"bottom[- ]right", low):
        warns.append("missing 'bottom-right empty' (YouTube timestamp badge covers it)")
    else:
        oks.append("bottom-right kept empty")

    mentions_photo = re.search(r"attached photo|first image|reference photo|my photo", low)
    wants_person = re.search(r"\b(man|woman|person|creator|guy|girl|boy|face)\b", low)
    if mentions_photo:
        if "exact face" not in low and "face unchanged" not in low and "keep the face" not in low:
            warns.append("photo is referenced but 'keep the exact face unchanged' is missing")
        else:
            oks.append("face-lock line present")
    elif wants_person:
        oks.append("person described without a photo (fine if no photo was attached)")

    if re.search(r"[\"“”'‘’]\s*[A-Z0-9][A-Z0-9 !?+\-]{2,}\s*[\"“”'‘’]", text):
        warns.append("looks like quoted text inside the prompt: put text on afterwards, not in the AI prompt")

    objs = {w for w in OBJECT_WORDS if re.search(r"\b" + w + r"s?\b", low)}
    if len(objs) > 3:
        warns.append("many objects (" + ", ".join(sorted(objs)) + "): keep ONE stake object")

    if len(re.findall(r"\band\b", low)) > 8:
        warns.append("many 'and' joins: split into one idea per line")

    return n, warns, oks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt", nargs="?", help="prompt text")
    ap.add_argument("--file", help="read prompt from a file")
    args = ap.parse_args()
    if args.file:
        with open(args.file, encoding="utf-8") as f:
            prompt = f.read()
    elif args.prompt:
        prompt = args.prompt
    else:
        ap.error("give a prompt or --file")

    n, warns, oks = check(prompt)
    for o in oks:
        print("OK   ", o)
    for w in warns:
        print("WARN ", w)
    print("RESULT", "PASS" if not warns else f"{len(warns)} WARN, fix and re-run")
    sys.exit(1 if warns else 0)


if __name__ == "__main__":
    main()
