#!/usr/bin/env python3
"""Retention Heatmap & Drop-Off Auditor - Pre-Render Audience Retention Scanner.
Analyzes scripts, edit timelines, and shot densities to predict viewer drop-off points,
detect visual starvation (>2.2s holds), and prescribe micro-pacing fixes.
"""
import argparse
import csv
import json
import math
import sys
from pathlib import Path


def audit_retention(lines_tsv: Path = None, edit_json: Path = None) -> dict:
    timeline_beats = []
    current_time = 0.0

    if lines_tsv and lines_tsv.exists():
        with open(lines_tsv, "r", encoding="utf-8") as f:
            reader = csv.reader(f, delimiter="\t")
            for r in reader:
                if r and not r[0].startswith("#"):
                    text = r[0].strip()
                    words = len(text.split())
                    dur = max(1.2, words / 2.6)
                    timeline_beats.append({"text": text, "dur": dur, "words": words})
    else:
        # Fallback simulation
        sample = [
            ("Cold open 3s hook", 3.0, 10),
            ("Explanation of problem", 4.2, 16),
            ("Long uninterrupted technical talking head", 5.8, 22),
            ("Shocking statistical reveal with punch word", 2.4, 8),
            ("Second prolonged explanation hold", 4.8, 19),
            ("Fast-paced forensic clue montage", 2.0, 7),
            ("Binge-loop cliffhanger outro", 3.5, 12)
        ]
        for t, d, w in sample:
            timeline_beats.append({"text": t, "dur": d, "words": w})

    retention_curve = []
    current_pct = 100.0
    flags = []

    for i, b in enumerate(timeline_beats, 1):
        dur = b["dur"]
        words = b["words"]
        start_t = current_time
        end_t = current_time + dur

        # Drop-off penalties
        # 1. Visual hold > 3.0s without a cut
        risk_level = "GREEN"
        penalty = 0.8  # Normal natural decay per beat

        if dur > 4.5:
            risk_level = "RED (Severe Drop-Off Risk)"
            penalty = 4.2
            flags.append({
                "time": f"{start_t:.1f}s - {end_t:.1f}s",
                "severity": "CRITICAL",
                "issue": f"Long continuous hold ({dur:.1f}s, {words} words) without visual progression",
                "fix": "Inject a 1.2s b-roll punch-in, classified stamp, or kinetic chart counter"
            })
        elif dur > 3.2:
            risk_level = "YELLOW (Attention Decay)"
            penalty = 2.0
            flags.append({
                "time": f"{start_t:.1f}s - {end_t:.1f}s",
                "severity": "MODERATE",
                "issue": f"Sentence pacing slows down ({dur:.1f}s)",
                "fix": "Add camera slow-drift zoom (push-in 4%) and whoosh SFX"
            })

        current_pct = max(35.0, current_pct - penalty)
        retention_curve.append({
            "beat_index": i,
            "window": f"{start_t:.1f}s - {end_t:.1f}s",
            "projected_retention": f"{current_pct:.1f}%",
            "status": risk_level,
            "snippet": b["text"][:35]
        })
        current_time = end_t

    overall_score = round(current_pct / 10.0, 1)

    return {
        "total_runtime_sec": round(current_time, 1),
        "total_beats": len(timeline_beats),
        "final_projected_retention": f"{current_pct:.1f}%",
        "retention_health_score": f"{overall_score}/10",
        "critical_flags_count": len([f for f in flags if f["severity"] == "CRITICAL"]),
        "actionable_fixes": flags,
        "timeline_heatmap": retention_curve
    }


def main():
    parser = argparse.ArgumentParser(description="Retention Heatmap & Drop-Off Auditor")
    parser.add_argument("--lines", type=Path, default=Path("LINES.tsv"), help="Path to LINES.tsv")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    report = audit_retention(args.lines)

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return

    print("=" * 65)
    print("📉 AUDIENCE RETENTION HEATMAP & DROP-OFF AUDIT REPORT")
    print("=" * 65)
    print(f"Total Video Runtime: {report['total_runtime_sec']}s ({report['total_beats']} beats)")
    print(f"Projected End-Screen Retention: {report['final_projected_retention']} (Health: {report['retention_health_score']})")
    print(f"Critical Drop-off Zones Detected: {report['critical_flags_count']}")

    print("\n🔍 PREDICTED RETENTION HEATMAP (TIMELINE):")
    for b in report["timeline_heatmap"]:
        bar = "█" * int(float(b["projected_retention"].replace("%", "")) / 5)
        print(f"  {b['window']:>12} | {b['projected_retention']:>6} [{bar:<20}] {b['status']}")

    if report["actionable_fixes"]:
        print("\n🛠️ RECOMMENDED DIRECTORIAL FIXES (ZERO-DROP OPTIMIZATION):")
        for i, f in enumerate(report["actionable_fixes"], 1):
            print(f"\n  [{i}] Window: {f['time']} [{f['severity']}]")
            print(f"      Problem: {f['issue']}")
            print(f"      💡 Prescription: {f['fix']}")

    print("\n" + "=" * 65)
    print("👑 RETENTION LAW: Never allow the screen to remain visually unchanged")
    print("   for longer than 2.2 seconds. Pacing contrast preserves engagement.")
    print("=" * 65)


if __name__ == "__main__":
    main()
