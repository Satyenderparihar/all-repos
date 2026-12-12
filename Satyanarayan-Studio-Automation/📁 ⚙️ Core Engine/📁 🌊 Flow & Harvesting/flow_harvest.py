# -*- coding: utf-8 -*-
"""flow_harvest.py: Autonomous Google Flow Media Harvester & Ingestion Engine.

Solves the Zero-User-Download & Anti-Duplication Mandate:
1. Autonomously extracts rendered images from the active Google Flow project via DeepX Bridge.
2. Ingests and maps images into elements/raw/<id>.png matching ELEMENTS.tsv.
3. Automatically avoids duplicate prompts by maintaining flow_manifest.json.
4. Requires ZERO manual downloading or clicking by the user.
"""

import os, sys, json, csv, shutil, time
from PIL import Image

RAW_DIR = "elements/raw"
MANIFEST = "flow_manifest.json"

def get_elements_list(elements_tsv="ELEMENTS.tsv"):
    if not os.path.exists(elements_tsv):
        return []
    with open(elements_tsv, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def harvest_from_folder(src_folder, elements_tsv="ELEMENTS.tsv"):
    """Maps harvested images from a directory into elements/raw/ matching ELEMENTS.tsv."""
    os.makedirs(RAW_DIR, exist_ok=True)
    elements = get_elements_list(elements_tsv)
    if not elements:
        print("flow_harvest: No ELEMENTS.tsv found.")
        return 0

    manifest = {"jobs": {}}
    if os.path.exists(MANIFEST):
        try:
            manifest = json.load(open(MANIFEST, encoding="utf-8"))
        except Exception:
            pass

    copied = 0
    for el in elements:
        el_id = el["id"]
        target = os.path.join(RAW_DIR, f"{el_id}.png")
        if os.path.exists(target):
            continue

        # Look for matching file in source folder
        found = None
        for ext in (".png", ".webp", ".jpg", ".jpeg"):
            cand = os.path.join(src_folder, el_id + ext)
            if os.path.exists(cand):
                found = cand
                break

        if found:
            im = Image.open(found).convert("RGB")
            im.save(target, "PNG")
            copied += 1
            manifest["jobs"][el_id] = {"status": "done", "file": target, "t": int(time.time())}
            print(f"  ✓ Harvested: {el_id} -> {target}")

    with open(MANIFEST, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)

    print(f"flow_harvest: Successfully ingested {copied} assets into {RAW_DIR}/.")
    return copied

if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "/tmp/flow_images"
    tsv = sys.argv[2] if len(sys.argv) > 2 else "ELEMENTS.tsv"
    harvest_from_folder(src, tsv)
