#!/usr/bin/env python3
"""Score and generate thumbnail TEXT (0-4 words) so the best line wins.

  python3 textcraft.py score "FAS GAYA" "AMAZING TRICK" "Rs 1 LAKH GAYA" --title "I Lost Rs 1,00,000 In 30 Days"
  python3 textcraft.py suggest --number "100 DIN" --subject "TRADING" --number2 "Rs 1" --lang hinglish --title "..."
  python3 textcraft.py score "..." --json

Rubric (each 0-2, scaled to /10): Cadence (short, spoken), Concreteness (number, name, stake),
Curiosity or emotion (open loop, feeling), Complement (does not repeat the title; needs --title),
Honesty (no hype or guarantee words), Readability (one script, no emoji, few lines).
9-10 BEST, 7-8.9 GOOD, below 7 REWORK. Heuristic only: pick by the stranger test, then A/B it.
"""
import argparse
import json
import re

STOP = {"the", "a", "an", "of", "for", "to", "in", "on", "and", "or", "is", "are", "with", "your", "you",
        "my", "i", "this", "that", "it", "how", "what", "why", "me", "ko", "ka", "ki", "ke", "se", "ne",
        "hai", "ho", "me", "mein", "par", "aur"}
VAGUE = {"amazing", "incredible", "insane", "crazy", "huge", "massive", "ultimate", "best", "powerful",
         "secret", "epic", "perfect", "shocking", "unbelievable", "mindblowing", "viral", "wow", "zabardast"}
CLAIMS = {"guaranteed", "guarantee", "100%", "sure", "surefire", "pakka", "risk-free", "riskfree",
          "no-loss", "noloss", "loss-free", "doubled", "jackpot", "assured", "never-lose"}
CLAIM_PHRASES = ["sure shot", "sureshot", "no loss", "100% profit", "guaranteed profit", "pakka profit",
                 "paisa double", "daily profit", "loss nahi", "no risk"]
OPEN_LOOP = {"kya", "kaun", "kyu", "kyun", "kaise", "kab", "kitna", "kahan", "sach", "jhooth", "vs", "why",
             "what", "how", "who", "or", "ya", "real", "fake", "truth", "wrong", "galat", "sahi"}
EMOTION = {"fas", "gaya", "khatam", "galti", "stop", "never", "dont", "don't", "mat", "nuksaan", "haar",
           "jeet", "dar", "scam", "danger", "failed", "fail", "quit", "lost", "gone", "dead", "last", "only",
           "sirf", "bina", "no", "pehle", "baad", "asli", "boom", "warning", "mistake", "rule"}
CONCRETE_MARK = re.compile(r"(\d|rs\b|₹|\$|%|\blakh\b|\bcr\b|\bcrore\b|\bdin\b|\bdays?\b|\bhours?\b|\bghante\b|"
                           r"\bghanta\b|\bmin\b|\bsec\b|\bweek\b|\bmonth\b)", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")


def words(t):
    return re.findall(r"[\w'%₹$]+", t.lower())


def has_dev(t):
    return any("ऀ" <= c <= "ॿ" for c in t)


def score(text, title=None):
    t = text.strip()
    ws = words(t)
    n, chars = len(ws), len(t)
    parts, tips = {}, []

    # Cadence
    if n == 0:
        parts["cadence"] = 0
    elif n <= 3 and chars <= 18:
        parts["cadence"] = 2
    elif n <= 4 and chars <= 24:
        parts["cadence"] = 1
        tips.append("trim to 3 words or fewer if you can")
    else:
        parts["cadence"] = 0
        tips.append("too long for a phone: cut to 1-3 words")

    # Concreteness
    if CONCRETE_MARK.search(t):
        parts["concrete"] = 2
    elif any(w in EMOTION for w in ws):
        parts["concrete"] = 1
        tips.append("add a number, amount or time frame if it is true in the video")
    else:
        parts["concrete"] = 0
        tips.append("abstract: add a number, amount, time frame or named thing")

    # Curiosity / emotion
    loop = "?" in t or any(w in OPEN_LOOP for w in ws)
    emo = any(w in EMOTION for w in ws)
    if loop and (emo or CONCRETE_MARK.search(t)):
        parts["curiosity"] = 2
    elif loop or emo:
        parts["curiosity"] = 1
        tips.append("pair a feeling or a question with a number for a stronger pull")
    else:
        parts["curiosity"] = 0
        tips.append("no question or feeling: add one open loop (KYA?, SACH?, vs) or an emotion word")

    # Complement
    if title:
        shared = (set(words(t)) - STOP) & (set(words(title)) - STOP)
        if not shared:
            parts["complement"] = 2
        elif len(shared) == 1:
            parts["complement"] = 1
            tips.append(f"repeats '{next(iter(shared))}' from the title: use a different fact")
        else:
            parts["complement"] = 0
            tips.append("repeats the title: say the stake, proof or reaction instead")

    # Honesty
    low = t.lower()
    if any(w in CLAIMS for w in ws) or any(p in low for p in CLAIM_PHRASES):
        parts["honesty"] = 0
        tips.append("guarantee or no-risk claim: remove it (misleading, and a policy and trust risk)")
    elif any(w in VAGUE for w in ws):
        parts["honesty"] = 1
        tips.append("hype word: swap for a number, a name or a feeling")
    else:
        parts["honesty"] = 2

    # Readability
    rd = 2
    if EMOJI.search(t):
        rd = 0
        tips.append("emoji will not render in the bold fonts: draw it as an icon instead")
    if has_dev(t) and re.search(r"[A-Za-z]", t):
        rd = 0
        tips.append("mixed Devanagari and Roman in one line: pick one script")
    if len(re.findall(r"[!?.]", t)) > 2:
        rd = min(rd, 1)
        tips.append("too much punctuation")
    parts["readability"] = rd

    total = sum(parts.values())
    scaled = round(10 * total / (2 * len(parts)), 1)
    if parts["honesty"] == 0:
        scaled = min(scaled, 5.0)
    verdict = "BEST" if scaled >= 9 else "GOOD" if scaled >= 7 else "REWORK"
    return {"text": t, "words": n, "score": scaled, "verdict": verdict, "parts": parts, "tips": tips}


TEMPLATES = {
    "hinglish": [
        ("{n}", "n"), ("{n} ME {s}", "ns"), ("{s} FAS GAYA", "s"), ("KYA MILA?", ""), ("{s}?", "s"),
        ("SACH YA JHOOTH?", ""), ("{n} vs {n2}", "n n2"), ("{s} KHATAM", "s"), ("GALTI: {s}", "s"),
        ("AISE NAHI", ""), ("{n} BAAD", "n"), ("SIRF {n}", "n"), ("BINA {s}", "s"), ("ASLI {s}", "s"),
        ("{s} KA SACH", "s"), ("PEHLE vs BAAD", ""), ("STOP {s}!", "s"), ("{n} GAYA", "n"),
        ("{s} KYUN FAIL?", "s"), ("SIRF 1 RULE", ""), ("AAGE KYA?", ""), ("{n} ME KYA HUA?", "n"),
    ],
    "english": [
        ("{n}", "n"), ("{n} OF {s}", "ns"), ("{s} FAILED", "s"), ("WHAT HAPPENED?", ""), ("{s}?", "s"),
        ("REAL OR FAKE?", ""), ("{n} vs {n2}", "n n2"), ("{s} GONE", "s"), ("DON'T {s}", "s"),
        ("WRONG WAY", ""), ("AFTER {n}", "n"), ("ONLY {n}", "n"), ("NO {s}", "s"), ("REAL {s}", "s"),
        ("THE {s} TRUTH", "s"), ("BEFORE vs AFTER", ""), ("STOP {s}!", "s"), ("I QUIT {s}", "s"),
        ("WHY {s} FAILS", "s"), ("1 RULE", ""), ("NOW WHAT?", ""),
    ],
}


def suggest(a):
    pool = TEMPLATES["english" if a.lang == "english" else "hinglish"]
    vals = {"n": a.number, "n2": a.number2, "s": (a.subject or "").upper() or None}
    out = []
    for tpl, need in pool:
        if any(not vals.get(k) for k in need.split()):
            continue
        out.append(tpl.format(n=vals["n"] or "", n2=vals["n2"] or "", s=vals["s"] or ""))
    return [score(t, a.title) for t in dict.fromkeys(out)]


def show(rows, limit=None):
    rows = sorted(rows, key=lambda r: -r["score"])
    for r in rows[:limit]:
        print(f'\n  "{r["text"]}"  {r["score"]}/10  {r["verdict"]}  ({r["words"]} words)')
        print("    " + "  ".join(f"{k}={v}" for k, v in r["parts"].items()))
        for tip in r["tips"]:
            print(f"    fix: {tip}")
    print("\nPick the top 2-3, check them with text_variants.py at phone size, then A/B (text vs no text).\n")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("score", help="score candidate texts")
    s.add_argument("texts", nargs="+")
    s.add_argument("--title")
    s.add_argument("--json", action="store_true")
    g = sub.add_parser("suggest", help="generate and rank candidates from templates")
    g.add_argument("--number", help='the stake, e.g. "100 DIN" or "Rs 1 LAKH" (only if true in the video)')
    g.add_argument("--number2", help="second number for a versus")
    g.add_argument("--subject", help="one word, e.g. TRADING")
    g.add_argument("--lang", choices=["hinglish", "english"], default="hinglish")
    g.add_argument("--title")
    g.add_argument("--top", type=int, default=8)
    g.add_argument("--json", action="store_true")
    a = p.parse_args()

    rows = [score(t, a.title) for t in a.texts] if a.cmd == "score" else suggest(a)
    if a.json:
        print(json.dumps(sorted(rows, key=lambda r: -r["score"]), indent=1, ensure_ascii=False))
    else:
        show(rows, None if a.cmd == "score" else a.top)


if __name__ == "__main__":
    main()
