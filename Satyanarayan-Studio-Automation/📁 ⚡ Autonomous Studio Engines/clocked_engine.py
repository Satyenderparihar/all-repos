#!/usr/bin/env python3
"""
Clocked AI Tool for AntiGem / Satyanarayan Studio
Fast Structured Decisions, Entity Extraction, and PII Masking
"""

import os
import sys
import json

def get_client():
    from clocked_sdk import Clocked
    api_key = os.getenv("CLOCKED_API_KEY")
    if not api_key:
        api_key = "clk_live_eBQy4BIblt1dM15b6LEyWgHOGqf9_dyHBV1k38BxCHo"
    return Clocked(api_key=api_key)

def cmd_test():
    client = get_client()
    res = client.decide(
        state="Test AntiGem connection to Clocked AI API",
        questions={
            "status": {
                "type": "choice",
                "criteria": {
                    "success": "Test passed successfully",
                    "failure": "Test failed"
                }
            }
        }
    )
    print("Clocked API Status: Connected and Verified")
    print(json.dumps(res, indent=2))

def cmd_mask(text):
    client = get_client()
    res = client.pii(text=text)
    entities = res.get("entities", [])
    masked_text = text
    # Replace from back to front to preserve string indices
    for ent in sorted(entities, key=lambda x: x["start"], reverse=True):
        val = ent["value"]
        t = ent["type"].upper()
        masked_text = masked_text[:ent["start"]] + f"[{t}]" + masked_text[ent["end"]:]
    
    print("Original:", text)
    print("Protected:", masked_text)
    print("Detected Entities:", [f"{e['type']}: {e['value']}" for e in entities])

def cmd_decide(statement, choices_csv):
    client = get_client()
    choices = [c.strip() for c in choices_csv.split(",")]
    criteria = {c: f"Category or outcome relates to {c}" for c in choices}
    res = client.decide(
        state=statement,
        questions={
            "decision": {
                "type": "choice",
                "criteria": criteria
            }
        }
    )
    ans = res.get("answers", {}).get("decision", {})
    choice = ans.get("choice")
    conf = ans.get("confidence", 0)
    print(f"Decision: {choice} (Confidence: {conf*100:.1f}%)")
    print(json.dumps(res, indent=2))

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python clocked_tool.py test")
        print("  python clocked_tool.py mask \"text with email/phone\"")
        print("  python clocked_tool.py decide \"statement\" \"option1,option2,option3\"")
        sys.exit(0)

    cmd = sys.argv[1].lower()
    if cmd == "test":
        cmd_test()
    elif cmd == "mask" and len(sys.argv) > 2:
        cmd_mask(" ".join(sys.argv[2:]))
    elif cmd == "decide" and len(sys.argv) > 3:
        cmd_decide(sys.argv[2], sys.argv[3])
    else:
        print("Invalid arguments. Run without args for help.")

if __name__ == "__main__":
    main()
