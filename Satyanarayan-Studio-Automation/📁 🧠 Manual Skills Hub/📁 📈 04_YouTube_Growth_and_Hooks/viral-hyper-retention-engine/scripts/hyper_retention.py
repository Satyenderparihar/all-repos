#!/usr/bin/env python3
"""
scripts/hyper_retention.py — MrBeast 1.1s Visual State Refresh & 20s Dopamine Reset Engine
Part of Satyanarayan Studio: viral-hyper-retention-engine

Analyzes video edit timelines (EDIT.json, WORDS.tsv, LINES.tsv) for visual fatigue,
guaranteeing a micro-state refresh every 1.1–1.6s and narrative dopamine resets every 20s.
"""

import os
import sys
import json
import math
import argparse

def parse_words_tsv(words_path):
    """Parses WORDS.tsv to get exact timestamps of lines and words."""
    words_map = {} # (line_id, word_clean) -> start_time
    line_bounds = {} # line_id -> (min_start, max_end)
    
    if not os.path.exists(words_path):
        return words_map, line_bounds
        
    with open(words_path, 'r', encoding='utf-8') as f:
        header = f.readline().strip().split('\t')
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) >= 5:
                l_id = parts[0].strip().lstrip('@')
                try:
                    start_t = float(parts[2])
                    end_t = float(parts[3])
                except ValueError:
                    continue
                word_clean = parts[4].strip(" ,.?!\":;*~_[]^")
                words_map[(l_id, word_clean)] = start_t
                
                if l_id not in line_bounds:
                    line_bounds[l_id] = [start_t, end_t]
                else:
                    line_bounds[l_id][0] = min(line_bounds[l_id][0], start_t)
                    line_bounds[l_id][1] = max(line_bounds[l_id][1], end_t)
                    
    return words_map, line_bounds

def parse_lines_tsv(lines_path):
    """Parses LINES.tsv into list of spoken lines with duration estimates or timing."""
    lines = []
    if not os.path.exists(lines_path):
        return lines
        
    with open(lines_path, 'r', encoding='utf-8') as f:
        for idx, line in enumerate(f):
            parts = line.strip().split('\t')
            if not parts or not parts[0]:
                continue
            text = parts[0]
            pause = float(parts[1]) if len(parts) > 1 and parts[1].replace('.', '', 1).isdigit() else 0.4
            word_count = len(text.split())
            spoken_dur = max(0.8, word_count / 2.6)
            total_dur = spoken_dur + pause
            lines.append({
                "index": idx + 1,
                "id": f"{idx+1:02d}",
                "text": text,
                "word_count": word_count,
                "spoken_dur": round(spoken_dur, 2),
                "pause": pause,
                "total_dur": round(total_dur, 2)
            })
    return lines

def analyze_timeline(edit_data, lines_data, words_map, line_bounds):
    """
    Audits every scene, item, camera change, and transition against MrBeast retention laws.
    """
    scenes = edit_data.get("scenes", []) if edit_data else []
    total_duration = 0.0
    visual_events = []
    
    if scenes:
        cur_time = 0.0
        for s_idx, scene in enumerate(scenes):
            scene_at = str(scene.get("at", "")).strip().lstrip('@')
            
            # Determine start time
            if scene_at in line_bounds:
                scene_start = line_bounds[scene_at][0]
                scene_end = line_bounds[scene_at][1] + 0.3
                dur = scene_end - scene_start
            else:
                dur = float(scene.get("duration", 3.0))
                scene_start = cur_time
                scene_end = cur_time + dur
                
            cur_time = scene_end
            total_duration = max(total_duration, scene_end)
            
            # Scene entrance event
            visual_events.append({
                "time": round(scene_start, 2),
                "type": "scene_cut",
                "label": f"Scene {s_idx+1}: {scene.get('layout', 'default')}"
            })
            
            # Camera move
            camera = scene.get("camera")
            if camera:
                cam_type = camera if isinstance(camera, str) else camera.get("type", "motion")
                visual_events.append({
                    "time": round(scene_start + 0.08, 2),
                    "type": "camera_motion",
                    "label": f"Camera: {cam_type}"
                })
                
            # Items in slots
            items = scene.get("items", [])
            for item in items:
                at_val = item.get("at")
                item_time = None
                
                # Check if 'at' is a word cued in WORDS.tsv
                if isinstance(at_val, str) and at_val:
                    clean_at = at_val.strip(" ,.?!\":;*~_[]^")
                    if (scene_at, clean_at) in words_map:
                        item_time = words_map[(scene_at, clean_at)]
                    elif clean_at.replace('.', '', 1).isdigit():
                        item_time = scene_start + float(clean_at)
                elif isinstance(at_val, (int, float)):
                    item_time = scene_start + float(at_val)
                    
                if item_time is None:
                    # Stagger items across scene
                    item_time = scene_start + 0.4
                    
                item_time = max(scene_start, min(scene_end, item_time))
                slot_name = item.get("slot") or item.get("type", "item")
                content_desc = item.get("text") or item.get("name") or slot_name
                visual_events.append({
                    "time": round(item_time, 2),
                    "type": f"item_{item.get('type', 'prop')}",
                    "label": f"Visual hit: {slot_name} ({str(content_desc)[:16]})"
                })
                
    elif lines_data:
        # Reconstruct timeline from spoken lines
        cur_time = 0.0
        for line in lines_data:
            visual_events.append({
                "time": round(cur_time, 2),
                "type": "line_entrance",
                "label": f"Line {line['index']}: {line['text'][:24]}..."
            })
            cur_time += line["total_dur"]
        total_duration = cur_time
    else:
        return None

    # Sort events chronologically
    visual_events.sort(key=lambda x: x["time"])
    
    # Filter duplicate events occurring within 0.05s
    deduped_events = []
    for ev in visual_events:
        if not deduped_events or (ev["time"] - deduped_events[-1]["time"]) >= 0.05:
            deduped_events.append(ev)
    visual_events = deduped_events

    # Analyze gaps (visual holds)
    danger_holds = []
    gaps = []
    for i in range(len(visual_events) - 1):
        t1 = visual_events[i]["time"]
        t2 = visual_events[i+1]["time"]
        gap = round(t2 - t1, 2)
        gaps.append(gap)
        if gap > 1.6:
            danger_holds.append({
                "start": round(t1, 2),
                "end": round(t2, 2),
                "gap": gap,
                "preceding_event": visual_events[i]["label"]
            })
            
    # Check end of video hold
    if visual_events and total_duration - visual_events[-1]["time"] > 1.6:
        gap = round(total_duration - visual_events[-1]["time"], 2)
        danger_holds.append({
            "start": round(visual_events[-1]["time"], 2),
            "end": round(total_duration, 2),
            "gap": gap,
            "preceding_event": visual_events[-1]["label"]
        })
        
    avg_gap = round(sum(gaps) / max(len(gaps), 1), 2)
    max_gap = round(max(gaps, default=0.0), 2)
    
    # Dopamine Reset Check (Every 18 - 22 seconds)
    dopamine_resets = []
    num_expected_resets = max(1, int(total_duration // 20))
    for r in range(1, num_expected_resets + 1):
        expected_window_start = (r * 20.0) - 3.0
        expected_window_end = (r * 20.0) + 3.0
        
        has_major_event = any(expected_window_start <= ev["time"] <= expected_window_end and
                              ev["type"] in ["scene_cut", "camera_motion"] for ev in visual_events)
        dopamine_resets.append({
            "target_time": f"{r * 20}s",
            "window": f"{round(expected_window_start, 1)}s - {round(expected_window_end, 1)}s",
            "satisfied": has_major_event
        })
        
    # Retention Score (0 - 100)
    score = 100.0
    for d in danger_holds:
        score -= min(10.0, (d["gap"] - 1.6) * 7.0)
    missing_resets = sum(1 for r in dopamine_resets if not r["satisfied"])
    score -= missing_resets * 9.0
    
    retention_score = int(max(30, min(99, score)))
    
    status = "👑 MRBEAST VIRAL TIER (90-100)" if retention_score >= 90 else \
             "⚡ HIGH RETENTION (80-89)" if retention_score >= 80 else \
             "⚠️ VIEWER DROP RISK (65-79)" if retention_score >= 65 else \
             "❌ SEVERE RETENTION DRAIN (<65)"
             
    return {
        "total_duration": round(total_duration, 2),
        "total_visual_events": len(visual_events),
        "events_per_minute": round((len(visual_events) / max(total_duration, 1)) * 60, 1),
        "average_visual_refresh": f"{avg_gap}s",
        "longest_visual_freeze": f"{max_gap}s",
        "danger_holds_count": len(danger_holds),
        "danger_holds": danger_holds,
        "dopamine_resets": dopamine_resets,
        "retention_score": retention_score,
        "retention_status": status
    }

def print_retention_report(audit):
    print("\n" + "=" * 68)
    print("  🔥 VIRAL HYPER RETENTION ENGINE // MRBEAST PACING AUDIT")
    print("=" * 68)
    print(f"  • Video Duration:      {audit['total_duration']}s")
    print(f"  • Visual Refresh Rate: Every {audit['average_visual_refresh']} (Target: 1.1s - 1.6s)")
    print(f"  • Visual Beat Density: {audit['events_per_minute']} beats / min")
    print(f"  • Longest Hold:        {audit['longest_visual_freeze']} (Danger if > 1.6s)")
    print(f"  • Retention Health:    {audit['retention_score']}/100 [{audit['retention_status']}]")
    print("-" * 68)
    
    if audit["danger_holds"]:
        print(f"  🚨 {len(audit['danger_holds'])} RETENTION DANGER ZONES DETECTED (Visual Freeze > 1.6s):")
        for h in audit["danger_holds"][:5]:
            print(f"    - Hold of {h['gap']}s from {h['start']}s to {h['end']}s (after: {h['preceding_event']})")
        if len(audit['danger_holds']) > 5:
            print(f"    ... and {len(audit['danger_holds']) - 5} more.")
        print("    👉 Recommendation: Insert a camera punch-in, sticker pop, or sound sting.")
    else:
        print("  ✅ 100% Zero Visual Holds: Continuous dynamic pacing maintained throughout!")
        
    print("-" * 68)
    print("  🔄 20-SECOND DOPAMINE RESETS:")
    for r in audit["dopamine_resets"]:
        mark = "✅ ACTIVE" if r["satisfied"] else "⚠️ MISSING (Add pattern interrupt)"
        print(f"    • {r['target_time']} Mark ({r['window']}): {mark}")
    print("=" * 68 + "\n")

def auto_patch_edit_json(edit_path, audit, output_path=None):
    if not os.path.exists(edit_path):
        return False
        
    with open(edit_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    scenes = data.get("scenes", [])
    patched_count = 0
    
    for scene in scenes:
        camera = scene.get("camera")
        items = scene.get("items", [])
        
        if not camera:
            scene["camera"] = "push_in"
            patched_count += 1
            
        if len(items) < 3:
            items.append({
                "type": "callout",
                "text": "KEY INSIGHT",
                "slot": "callout",
                "motion": "spring_pop"
            })
            patched_count += 1
            
    out_file = output_path or edit_path
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    print(f"  🛠️ Auto-Patched EDIT.json: Injected {patched_count} micro-camera & visual state refresh beats into {out_file}!")
    return True

def main():
    parser = argparse.ArgumentParser(description="MrBeast 1.1s Visual State Refresh & 20s Dopamine Reset Engine")
    parser.add_argument("--project", "-p", help="Path to Satyanarayan Studio project directory")
    parser.add_argument("--edit", "-e", help="Path to EDIT.json file")
    parser.add_argument("--lines", "-l", help="Path to LINES.tsv file")
    parser.add_argument("--words", "-w", help="Path to WORDS.tsv file")
    parser.add_argument("--patch", action="store_true", help="Auto-patch EDIT.json to fix visual holds")
    parser.add_argument("--json", action="store_true", help="Output results as JSON")
    args = parser.parse_args()
    
    edit_path = args.edit
    lines_path = args.lines
    words_path = args.words
    
    if args.project:
        candidate_sub = os.path.join(args.project, "05_Script_and_Project_Files")
        search_dirs = [candidate_sub, args.project]
        
        for d in search_dirs:
            if not edit_path and os.path.exists(os.path.join(d, "EDIT.json")):
                edit_path = os.path.join(d, "EDIT.json")
            if not lines_path and os.path.exists(os.path.join(d, "LINES.tsv")):
                lines_path = os.path.join(d, "LINES.tsv")
            if not words_path and os.path.exists(os.path.join(d, "WORDS.tsv")):
                words_path = os.path.join(d, "WORDS.tsv")
                
    edit_data = None
    if edit_path and os.path.exists(edit_path):
        with open(edit_path, 'r', encoding='utf-8') as f:
            edit_data = json.load(f)
            
    lines_data = parse_lines_tsv(lines_path) if lines_path else []
    words_map, line_bounds = parse_words_tsv(words_path) if words_path else ({}, {})
    
    if not edit_data and not lines_data:
        print("Error: Please provide a valid project folder, EDIT.json, or LINES.tsv file.", file=sys.stderr)
        sys.exit(1)
        
    audit = analyze_timeline(edit_data, lines_data, words_map, line_bounds)
    
    if args.json:
        print(json.dumps(audit, indent=2))
    else:
        print_retention_report(audit)
        
    if args.patch and edit_path:
        auto_patch_edit_json(edit_path, audit)

if __name__ == "__main__":
    main()
