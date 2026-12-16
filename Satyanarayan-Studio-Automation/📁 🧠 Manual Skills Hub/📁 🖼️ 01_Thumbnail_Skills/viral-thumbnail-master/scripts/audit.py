#!/usr/bin/env python3
"""Audit thumbnails: phone-size contrast, color punch, focal point, bottom-right clutter,
and how different each one looks from competitor thumbnails and from your other variants.

Usage:
  python3 audit.py v1.png v2.png v3.png --competitors c1.png c2.png c3.png c4.png

Heuristics only (no face or text detection). Use them as a second opinion next to the
stranger test and the squint test, never as a guarantee of CTR.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image

W, H = 1280, 720


def load(path):
    img = Image.open(path).convert("RGB")
    scale = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    left, top = (img.width - W) // 2, (img.height - H) // 2
    return img.crop((left, top, left + W, top + H))


def features(img):
    small = img.resize((320, 180), Image.LANCZOS)
    hsv = np.asarray(small.convert("HSV"), dtype=np.float32) / 255.0
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    gray = np.asarray(small.convert("L"), dtype=np.float32)
    edge = np.abs(np.diff(gray, axis=0))[:, :-1] + np.abs(np.diff(gray, axis=1))[:-1, :]

    mask = s > 0.2
    weights = (s * v)[mask]
    hue, _ = np.histogram(h[mask], bins=12, range=(0, 1), weights=weights)
    hue = hue / hue.sum() if hue.sum() > 0 else hue

    eh, ew = edge.shape
    grid = np.array([[edge[i * eh // 3:(i + 1) * eh // 3, j * ew // 3:(j + 1) * ew // 3].sum()
                      for j in range(3)] for i in range(3)])
    grid = grid / grid.sum() if grid.sum() > 0 else grid

    phone = np.asarray(img.resize((168, 94), Image.LANCZOS).convert("L"), dtype=np.float32)
    p5, p95 = np.percentile(phone, [5, 95])
    br = edge[int(eh * 0.80):, int(ew * 0.78):]
    br_ratio = float(br.mean() / edge.mean()) if edge.mean() > 0 else 0.0

    q = small.quantize(colors=5, method=Image.MEDIANCUT)
    pal = q.getpalette()[:15]
    colors = sorted(q.getcolors(), reverse=True)
    dominant = ["#%02x%02x%02x" % tuple(pal[i * 3:i * 3 + 3]) for _, i in colors]

    flat = np.sort(grid.flatten())[::-1]
    return {
        "hue": hue, "grid": grid, "mean_l": float(gray.mean()),
        "range": float(p95 - p5), "vivid": float(((s > 0.55) & (v > 0.5)).mean()),
        "br_ratio": br_ratio, "top2": float(flat[:2].sum()),
        "center_col": float(grid[:, 1].sum()), "dominant": dominant,
    }


def distance(a, b):
    hue_d = 0.5 * np.abs(a["hue"] - b["hue"]).sum()
    layout_d = 0.5 * np.abs(a["grid"] - b["grid"]).sum()
    bright_d = abs(a["mean_l"] - b["mean_l"]) / 255.0
    return 0.55 * hue_d + 0.30 * layout_d + 0.15 * bright_d


def uniqueness(d):
    return int(min(100, round(100 * d / 0.45)))


def verdict(score):
    if score < 30:
        return "looks like the pack"
    if score < 60:
        return "somewhat distinct"
    return "distinct"


def checks(f):
    out = []

    def add(ok, good, bad):
        out.append(("PASS" if ok else "WARN", good if ok else bad))

    add(f["range"] >= 110, "phone-size contrast is strong",
        "low contrast at phone size: darken the background or brighten the subject")
    add(f["vivid"] >= 0.08, "color has punch",
        "muted colors: add one saturated hero color on a complementary background")
    add(f["br_ratio"] <= 1.4, "bottom-right corner is quiet",
        "bottom-right is busy: YouTube's duration badge will cover it")
    add(f["top2"] >= 0.30, "clear focal area",
        "detail is scattered: no clear focal point, simplify to one subject")
    add(f["center_col"] <= 0.55, "subject not locked to dead center",
        "most detail is dead center: try the rule of thirds")
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("images", nargs="+", help="your thumbnail(s)")
    p.add_argument("--competitors", nargs="*", default=[], help="thumbnails from the same niche")
    p.add_argument("--json", action="store_true", help="print machine-readable output")
    a = p.parse_args()

    mine = {path: features(load(path)) for path in a.images}
    comp = {path: features(load(path)) for path in a.competitors}
    report = {}

    for path, f in mine.items():
        entry = {"checks": checks(f), "dominant_colors": f["dominant"]}
        if comp:
            name, d = min(((n, distance(f, c)) for n, c in comp.items()), key=lambda x: x[1])
            entry["uniqueness_vs_niche"] = uniqueness(d)
            entry["closest_competitor"] = Path(name).name
            entry["niche_verdict"] = verdict(uniqueness(d))
        report[path] = entry

    pairs = []
    keys = list(mine)
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            score = uniqueness(distance(mine[keys[i]], mine[keys[j]]))
            pairs.append((Path(keys[i]).name, Path(keys[j]).name, score))

    if a.json:
        print(json.dumps({"images": report, "variant_pairs": pairs}, indent=2, default=str))
        return

    for path, entry in report.items():
        print(f"\n== {Path(path).name} ==")
        print("dominant colors:", " ".join(entry["dominant_colors"]))
        for status, msg in entry["checks"]:
            print(f"  [{status}] {msg}")
        if "uniqueness_vs_niche" in entry:
            print(f"  uniqueness vs niche: {entry['uniqueness_vs_niche']}/100 ({entry['niche_verdict']}), "
                  f"closest look-alike: {entry['closest_competitor']}")
    if pairs:
        print("\n== how different are your variants from each other ==")
        for x, y, score in pairs:
            note = "too similar: change the idea, not just the color" if score < 30 else "ok"
            print(f"  {x} vs {y}: {score}/100 ({note})")
    print("\nHeuristic only. Also do the stranger test and the squint test; confirm winners with YouTube Test & compare.")


if __name__ == "__main__":
    main()
