#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""img_to_text.py -- Superfast Multi-Core Batch Image-to-Text (OCR) Engine.

Designed to extract clean text from 1 image OR 1,00,000+ (lakhs of) images with
zero temporary files, bounded RAM, parallel CPU scaling, dark-header auto-fix,
multi-column spatial layout reconstruction, and instant checkpoint/resume.

Usage:
  python studio.py ocr image.jpg
  python studio.py ocr /path/to/folder --recursive --out extracted.md
  python studio.py ocr /path/to/100k_imgs --recursive --fast --format jsonl --out data.jsonl --resume
  python studio.py ocr --whatsapp --out whatsapp_text.md
  python img_to_text.py slide.jpg --format cards
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import glob
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, Iterator, List, Optional, Tuple

import numpy as np
from PIL import Image, ImageFilter, ImageOps

try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

SUPPORTED_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff", ".gif"}
SKIP_DIR_NAMES = {".git", ".thumbnails", ".trashed", "__pycache__", "node_modules"}
DEFAULT_PREPROCESS_DARK_THRESHOLD = 115


@dataclass
class OCRConfig:
    lang: str = "eng"
    psm: str = "11"
    oem: str = "1"
    fast: bool = False
    preprocess: str = "auto"  # auto | none | invert | sharpen
    upscale: float = 1.0
    max_dim: int = 0
    workers: int = max(1, (os.cpu_count() or 4))
    tsv: bool = False
    recursive: bool = False
    resume: bool = False
    per_image: bool = False
    out_format: str = "auto"  # auto | md | txt | jsonl | json | tsv | cards
    quiet: bool = False
    tessdata_dir: Optional[str] = None
    tesseract_bin: Optional[str] = None


def find_tesseract_binary(explicit: Optional[str] = None) -> str:
    """Locate the native tesseract executable across Android Termux, Linux, macOS, and Windows."""
    if explicit and os.path.isfile(explicit):
        return explicit
    found = shutil.which("tesseract")
    if found:
        return found
    candidates = [
        "/data/data/com.termux/files/usr/bin/tesseract",
        "/usr/local/bin/tesseract",
        "/opt/homebrew/bin/tesseract",
        "/usr/bin/tesseract",
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    ]
    for cand in candidates:
        if os.path.isfile(cand):
            return cand
    raise FileNotFoundError(
        "Tesseract OCR binary not found. Install via: pkg install tesseract (Termux), "
        "apt install tesseract-ocr (Linux), brew install tesseract (macOS), or winget install UB-Mannheim.TesseractOCR."
    )


def resolve_tessdata_prefix(fast: bool = False, explicit: Optional[str] = None) -> Optional[str]:
    """Select tessdata_fast (if requested and available) or default system tessdata."""
    if explicit and os.path.isdir(explicit):
        return explicit
    prefix = os.environ.get("PREFIX", "/data/data/com.termux/files/usr")
    if fast:
        for cand in [
            os.path.join(prefix, "share", "tessdata_fast"),
            "/usr/share/tesseract-ocr/tessdata_fast",
        ]:
            if os.path.isdir(cand) and any(f.endswith(".traineddata") for f in os.listdir(cand)):
                return cand
    return os.environ.get("TESSDATA_PREFIX") or None


def collect_image_paths(
    inputs: List[str],
    recursive: bool = False,
    from_downloads: bool = False,
    from_screenshots: bool = False,
    from_whatsapp: bool = False,
    limit: int = 0,
) -> List[Path]:
    """Resolve file paths, folders, globs, @list files, and Android quick folders safely."""
    targets: List[str] = list(inputs)
    if from_downloads:
        targets.append("/storage/emulated/0/Download")
    if from_screenshots:
        targets.append("/storage/emulated/0/Pictures/Screenshots")
    if from_whatsapp:
        targets.append("/storage/emulated/0/Pictures/WhatsApp")

    seen: set[str] = set()
    collected: List[Path] = []

    def _add(p: Path) -> None:
        if p.suffix.lower() not in SUPPORTED_EXTS or not p.is_file():
            return
        try:
            key = os.path.realpath(str(p))
        except OSError:
            key = str(p)
        if key not in seen:
            seen.add(key)
            collected.append(p)

    for raw in targets:
        if raw.startswith("@") and os.path.isfile(raw[1:]):
            with open(raw[1:], encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        _add(Path(line).expanduser())
            continue

        expanded = os.path.expanduser(raw)
        if any(ch in expanded for ch in "*?[]"):
            for match in sorted(glob.glob(expanded, recursive=recursive)):
                _add(Path(match))
            continue

        p = Path(expanded)
        if p.is_file():
            _add(p)
        elif p.is_dir():
            if recursive:
                for root, dirs, files in os.walk(p):
                    dirs[:] = sorted(d for d in dirs if d not in SKIP_DIR_NAMES and not d.startswith("."))
                    for fname in sorted(files):
                        if not fname.startswith("."):
                            _add(Path(root) / fname)
            else:
                for child in sorted(p.iterdir()):
                    if child.is_file() and not child.name.startswith("."):
                        _add(child)

        if limit > 0 and len(collected) >= limit:
            break

    return collected[:limit] if limit > 0 else collected


def prepare_pgm_bytes(
    img_path: Path,
    preprocess: str = "auto",
    upscale: float = 1.0,
    max_dim: int = 0,
) -> Tuple[bytes, int, int]:
    """Load an image, normalize orientation & dark banners, and encode to raw PGM P5 bytes in RAM."""
    with Image.open(img_path) as raw_im:
        im = ImageOps.exif_transpose(raw_im).convert("L")
        w, h = im.size

        if upscale and abs(upscale - 1.0) > 1e-3:
            nw, nh = max(1, int(w * upscale)), max(1, int(h * upscale))
            im = im.resize((nw, nh), Image.Resampling.LANCZOS)
            w, h = im.size

        if max_dim > 0 and max(w, h) > max_dim:
            scale = max_dim / float(max(w, h))
            im = im.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.Resampling.BILINEAR)
            w, h = im.size

        if preprocess == "sharpen":
            im = ImageOps.autocontrast(im.filter(ImageFilter.SHARPEN), cutoff=1)

        arr = np.asarray(im, dtype=np.uint8)
        if preprocess == "invert":
            arr = 255 - arr
        elif preprocess in ("auto", "sharpen"):
            # Flip dark horizontal bands (e.g. navy infographic headers) locally so white-on-dark reads crisply.
            row_med = np.median(arr, axis=1)
            dark_mask = row_med < DEFAULT_PREPROCESS_DARK_THRESHOLD
            if np.any(dark_mask):
                arr = arr.copy()
                arr[dark_mask] = 255 - arr[dark_mask]

        if not arr.flags["C_CONTIGUOUS"]:
            arr = np.ascontiguousarray(arr)

        header = f"P5\n{w} {h}\n255\n".encode("ascii")
        return header + arr.tobytes(), w, h


def parse_tsv_words(tsv_raw: str) -> List[Dict]:
    """Parse Tesseract TSV word-level records with bounding boxes."""
    words: List[Dict] = []
    reader = csv.DictReader(io.StringIO(tsv_raw), delimiter="\t")
    for row in reader:
        try:
            level = int(row.get("level") or 0)
            txt = (row.get("text") or "").strip()
            if level != 5 or not txt:
                continue
            words.append(
                {
                    "text": txt,
                    "left": int(row["left"]),
                    "top": int(row["top"]),
                    "width": int(row["width"]),
                    "height": int(row["height"]),
                    "conf": float(row.get("conf") or -1),
                    "block": int(row.get("block_num") or 0),
                    "par": int(row.get("par_num") or 0),
                    "line": int(row.get("line_num") or 0),
                }
            )
        except (ValueError, KeyError, TypeError):
            continue
    return words


def reconstruct_text_from_tsv(words: List[Dict], img_w: int) -> str:
    """Group TSV words into clean column-ordered reading lines."""
    if not words:
        return ""

    # Group words by native Tesseract line ID first
    line_groups: Dict[Tuple[int, int, int], List[Dict]] = {}
    for w in words:
        key = (w["block"], w["par"], w["line"])
        line_groups.setdefault(key, []).append(w)

    lines = []
    for grp in line_groups.values():
        grp.sort(key=lambda item: item["left"])
        x0 = grp[0]["left"]
        y0 = min(item["top"] for item in grp)
        x1 = max(item["left"] + item["width"] for item in grp)
        txt = " ".join(item["text"] for item in grp)
        lines.append({"x0": x0, "y0": y0, "x1": x1, "text": txt})

    # Detect two-column layout: if body lines cluster clearly left vs right of midpoint
    mid = img_w * 0.48
    left_lines = [ln for ln in lines if ln["x1"] <= img_w * 0.54]
    right_lines = [ln for ln in lines if ln["x0"] >= img_w * 0.46]
    span_lines = [ln for ln in lines if ln not in left_lines and ln not in right_lines]

    if len(left_lines) >= 6 and len(right_lines) >= 6:
        span_lines.sort(key=lambda ln: (ln["y0"], ln["x0"]))
        left_lines.sort(key=lambda ln: (ln["y0"], ln["x0"]))
        right_lines.sort(key=lambda ln: (ln["y0"], ln["x0"]))
        top_spans = [ln["text"] for ln in span_lines if ln["y0"] < min(left_lines[0]["y0"], right_lines[0]["y0"]) + 30]
        bottom_spans = [ln["text"] for ln in span_lines if ln["text"] not in top_spans]
        parts = top_spans + [ln["text"] for ln in left_lines] + [ln["text"] for ln in right_lines] + bottom_spans
        return "\n".join(parts)

    lines.sort(key=lambda ln: (ln["y0"], ln["x0"]))
    return "\n".join(ln["text"] for ln in lines)


def extract_shortcut_cards(words: List[Dict], img_w: int) -> List[Dict[str, str]]:
    """Extract `/shortcut` + description pairs when OCR'ing 2-column prompt card infographics."""
    if not words:
        return []

    line_groups: Dict[Tuple[int, int, int], List[Dict]] = {}
    for w in words:
        key = (w["block"], w["par"], w["line"])
        line_groups.setdefault(key, []).append(w)

    lines = []
    for grp in line_groups.values():
        grp.sort(key=lambda item: item["left"])
        txt = " ".join(item["text"] for item in grp).strip()
        lines.append(
            {
                "x0": grp[0]["left"],
                "y0": min(item["top"] for item in grp),
                "x1": max(item["left"] + item["width"] for item in grp),
                "text": txt,
            }
        )

    half_w = img_w * 0.48
    cmd_re = re.compile(r"(/(?:[a-zA-Z0-9][a-zA-Z0-9_-]{1,}(?:\s+[a-z0-9_-]{2,})?))")
    cards: List[Dict[str, str]] = []

    for col_idx, col_filter in enumerate((lambda x: x["x0"] < half_w, lambda x: x["x0"] >= half_w)):
        col_lines = sorted((ln for ln in lines if col_filter(ln)), key=lambda ln: (ln["y0"], ln["x0"]))
        for i, ln in enumerate(col_lines):
            m = cmd_re.search(ln["text"])
            if not m:
                continue
            # Full token until end of line if command had an internal space only when lowercase words follow? Keep primary token.
            shortcut = m.group(1)
            desc = ""
            # Look at subsequent lines aligned horizontally with the command text (skip left number badge pill!).
            for j in range(i + 1, min(i + 5, len(col_lines))):
                cand = col_lines[j]
                dy = cand["y0"] - ln["y0"]
                if dy > 105:
                    break
                if cand["x0"] < ln["x0"] - 22:
                    # Likely the circular index badge ("01".."28") in the left gutter.
                    continue
                ctext = cand["text"].strip()
                if not ctext or cmd_re.search(ctext) or re.fullmatch(r"[\dIl|OoSsTtFf]{1,3}", ctext):
                    continue
                if ctext.lower().startswith("descriptive shortcuts"):
                    continue
                desc = (desc + " " + ctext).strip() if desc else ctext
                break
            cards.append({"column": str(col_idx + 1), "shortcut": shortcut, "description": desc})

    return cards


def ocr_single_image(
    img_path: Path,
    cfg: OCRConfig,
    base_dir: Optional[Path] = None,
) -> Dict:
    """Process one image cleanly via in-memory PGM -> tesseract stdin -> structured result dict."""
    t0 = time.perf_counter()
    tess_bin = cfg.tesseract_bin or find_tesseract_binary()
    tessdata_prefix = resolve_tessdata_prefix(cfg.fast, cfg.tessdata_dir)
    want_tsv = cfg.tsv or cfg.out_format in ("tsv", "cards")

    try:
        pgm_bytes, w, h = prepare_pgm_bytes(
            img_path,
            preprocess=cfg.preprocess,
            upscale=cfg.upscale,
            max_dim=cfg.max_dim,
        )
        env = os.environ.copy()
        env["OMP_THREAD_LIMIT"] = "1"
        if tessdata_prefix:
            env["TESSDATA_PREFIX"] = tessdata_prefix

        cmd = [
            tess_bin,
            "stdin",
            "stdout",
            "--psm",
            cfg.psm,
            "--oem",
            cfg.oem,
            "-l",
            cfg.lang,
        ]
        if want_tsv:
            cmd.append("tsv")

        proc = subprocess.run(cmd, input=pgm_bytes, capture_output=True, env=env, timeout=120)
        if proc.returncode != 0:
            err_msg = proc.stderr.decode("utf-8", "replace").strip()
            raise RuntimeError(f"tesseract exit {proc.returncode}: {err_msg}")

        raw_out = proc.stdout.decode("utf-8", "replace")
        words: List[Dict] = []
        cards: List[Dict[str, str]] = []
        if want_tsv:
            words = parse_tsv_words(raw_out)
            text = reconstruct_text_from_tsv(words, w)
            if cfg.out_format == "cards":
                cards = extract_shortcut_cards(words, w)
        else:
            lines = [ln.rstrip() for ln in raw_out.splitlines() if ln.strip()]
            text = "\n".join(lines)

        st = img_path.stat()
        rel = str(img_path.relative_to(base_dir)) if base_dir and _is_relative_to(img_path, base_dir) else img_path.name
        return {
            "path": str(img_path),
            "rel_path": rel,
            "size": st.st_size,
            "mtime_ns": st.st_mtime_ns,
            "width": w,
            "height": h,
            "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 1),
            "text": text,
            "cards": cards,
            "tsv_raw": raw_out if cfg.out_format == "tsv" else "",
            "error": None,
        }
    except Exception as exc:
        return {
            "path": str(img_path),
            "rel_path": img_path.name,
            "size": 0,
            "mtime_ns": 0,
            "width": 0,
            "height": 0,
            "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 1),
            "text": "",
            "cards": [],
            "tsv_raw": "",
            "error": str(exc),
        }


def _is_relative_to(p: Path, other: Path) -> bool:
    try:
        p.relative_to(other)
        return True
    except ValueError:
        return False


def _load_checkpoint(ckpt_path: Path) -> set[Tuple[str, int, int]]:
    done: set[Tuple[str, int, int]] = set()
    if not ckpt_path.is_file():
        return done
    with open(ckpt_path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
                if not rec.get("error"):
                    done.add((rec["path"], int(rec.get("size", 0)), int(rec.get("mtime_ns", 0))))
            except Exception:
                continue
    return done


def _infer_format(out_path: Optional[Path], explicit: str) -> str:
    if explicit != "auto":
        return explicit
    if not out_path:
        return "txt"
    ext = out_path.suffix.lower()
    return {
        ".md": "md",
        ".markdown": "md",
        ".jsonl": "jsonl",
        ".json": "json",
        ".tsv": "tsv",
        ".txt": "txt",
    }.get(ext, "txt")


def _format_record_text(rec: Dict, fmt: str, idx: int) -> str:
    if fmt == "jsonl":
        slim = {k: v for k, v in rec.items() if k != "tsv_raw"}
        return json.dumps(slim, ensure_ascii=False) + "\n"
    if fmt == "tsv":
        return f"# {rec['path']}\n" + (rec.get("tsv_raw") or "") + "\n"
    if fmt == "cards":
        cards = rec.get("cards") or []
        buf = [f"## {idx}. {rec['rel_path']}\n\n"]
        if cards:
            buf.append("| # | Shortcut | Description |\n| :---: | :--- | :--- |\n")
            for ci, c in enumerate(cards, 1):
                buf.append(f"| {ci:02d} | `{c['shortcut']}` | {c['description']} |\n")
        else:
            buf.append(rec.get("text", "") + "\n")
        buf.append("\n---\n\n")
        return "".join(buf)
    if fmt == "md":
        body = rec.get("text") or f"_Error: {rec.get('error')}_"
        return f"## {idx}. {rec['rel_path']}\n\n```text\n{body}\n```\n\n"
    # txt
    body = rec.get("text") or f"[ERROR] {rec.get('error')}"
    return f"=== [{idx}] {rec['rel_path']} ({rec['elapsed_ms']} ms) ===\n{body}\n\n"


def run_batch(paths: List[Path], cfg: OCRConfig, out_path: Optional[Path] = None, base_dir: Optional[Path] = None) -> Dict:
    """Execute bounded-memory parallel OCR across N (up to 100,000+) images with streaming writes & resume."""
    t_start = time.perf_counter()
    cfg.tesseract_bin = find_tesseract_binary(cfg.tesseract_bin)
    fmt = _infer_format(out_path, cfg.out_format)
    cfg.out_format = fmt

    ckpt_path: Optional[Path] = None
    already_done: set[Tuple[str, int, int]] = set()
    if cfg.resume and out_path:
        ckpt_path = out_path.with_suffix(out_path.suffix + ".ckpt.jsonl")
        already_done = _load_checkpoint(ckpt_path)

    todo: List[Path] = []
    skipped = 0
    for p in paths:
        if already_done:
            try:
                st = p.stat()
                if (str(p), st.st_size, st.st_mtime_ns) in already_done:
                    skipped += 1
                    continue
            except OSError:
                pass
        todo.append(p)

    if out_path:
        out_path.parent.mkdir(parents=True, exist_ok=True)

    mode = "a" if (cfg.resume and out_path and out_path.exists() and fmt != "json") else "w"
    out_fp = open(out_path, mode, encoding="utf-8") if out_path else None
    ckpt_fp = open(ckpt_path, "a", encoding="utf-8") if ckpt_path else None
    json_records: List[Dict] = []

    if out_fp and mode == "w" and fmt == "md":
        out_fp.write(f"# Image-to-Text OCR Extraction ({len(paths)} images)\n\n")
    elif out_fp and mode == "w" and fmt == "cards":
        out_fp.write(f"# Prompt Cards & Text Extraction ({len(paths)} images)\n\n")

    processed = 0
    errors = 0
    max_in_flight = max(cfg.workers * 4, 8)
    it: Iterator[Path] = iter(todo)

    def _handle_result(rec: Dict, seq_idx: int) -> None:
        nonlocal processed, errors
        processed += 1
        if rec.get("error"):
            errors += 1

        if cfg.per_image and not rec.get("error"):
            side_ext = ".md" if fmt in ("md", "cards") else ".txt"
            side_path = Path(rec["path"]).with_suffix(side_ext)
            side_path.write_text(_format_record_text(rec, fmt, seq_idx), encoding="utf-8")

        if fmt == "json":
            json_records.append({k: v for k, v in rec.items() if k != "tsv_raw"})
        elif out_fp:
            out_fp.write(_format_record_text(rec, fmt, seq_idx))
            if processed % 25 == 0:
                out_fp.flush()
        else:
            sys.stdout.write(_format_record_text(rec, fmt, seq_idx))

        if ckpt_fp:
            ckpt_rec = {
                "path": rec["path"],
                "size": rec["size"],
                "mtime_ns": rec["mtime_ns"],
                "error": rec["error"],
            }
            ckpt_fp.write(json.dumps(ckpt_rec, ensure_ascii=False) + "\n")
            if processed % 25 == 0:
                ckpt_fp.flush()

        if not cfg.quiet and (processed == len(todo) or processed % 20 == 0):
            dt = max(1e-3, time.perf_counter() - t_start)
            rate = processed / dt
            eta = (len(todo) - processed) / max(rate, 1e-6)
            print(
                f"[OCR] {processed}/{len(todo)} done ({rate:.2f} img/s, errors={errors}, ETA={eta:.1f}s)",
                file=sys.stderr,
                flush=True,
            )

    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=cfg.workers) as pool:
            pending: Dict[concurrent.futures.Future, int] = {}
            next_idx = skipped + 1

            while len(pending) < max_in_flight:
                p = next(it, None)
                if p is None:
                    break
                fut = pool.submit(ocr_single_image, p, cfg, base_dir)
                pending[fut] = next_idx
                next_idx += 1

            ordered_buffer: Dict[int, Dict] = {}
            flush_idx = skipped + 1

            while pending:
                done_futs, _ = concurrent.futures.wait(
                    pending.keys(), return_when=concurrent.futures.FIRST_COMPLETED
                )
                for fut in done_futs:
                    idx = pending.pop(fut)
                    ordered_buffer[idx] = fut.result()
                    nxt = next(it, None)
                    if nxt is not None:
                        pending[pool.submit(ocr_single_image, nxt, cfg, base_dir)] = next_idx
                        next_idx += 1

                # Emit in deterministic input order whenever ready; keeps RAM O(workers).
                while flush_idx in ordered_buffer:
                    _handle_result(ordered_buffer.pop(flush_idx), flush_idx)
                    flush_idx += 1

            for idx in sorted(ordered_buffer):
                _handle_result(ordered_buffer[idx], idx)

        if fmt == "json":
            payload = json.dumps(json_records, ensure_ascii=False, indent=2)
            if out_fp:
                out_fp.write(payload + "\n")
            else:
                sys.stdout.write(payload + "\n")
    finally:
        if out_fp:
            out_fp.close()
        if ckpt_fp:
            ckpt_fp.close()

    total_sec = round(time.perf_counter() - t_start, 3)
    return {
        "total_input": len(paths),
        "skipped_resumed": skipped,
        "processed": processed,
        "errors": errors,
        "elapsed_sec": total_sec,
        "imgs_per_sec": round(processed / max(total_sec, 1e-6), 2),
        "out_path": str(out_path) if out_path else None,
        "format": fmt,
    }


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="studio.py ocr",
        description="Satyanarayan Superfast Offline Multi-Core Image-to-Text (OCR) Engine",
    )
    p.add_argument("inputs", nargs="*", help="Image file(s), folder(s), globs, or @filelist.txt")
    p.add_argument("-o", "--out", type=str, default=None, help="Output file (.md, .txt, .jsonl, .json, .tsv)")
    p.add_argument(
        "-f",
        "--format",
        default="auto",
        choices=["auto", "md", "txt", "jsonl", "json", "tsv", "cards"],
        help="Output format (auto infers from --out extension; 'cards' parses /shortcut infographics)",
    )
    p.add_argument("-l", "--lang", default="eng", help="Tesseract language(s), e.g. eng or eng+hin")
    p.add_argument("--psm", default="11", help="Tesseract page segmentation mode (default: 11 sparse, 3 auto, 6 block)")
    p.add_argument("--fast", action="store_true", help="Use tessdata_fast (2-3x faster for 10,000+ / lakh batches)")
    p.add_argument(
        "--preprocess",
        default="auto",
        choices=["auto", "none", "invert", "sharpen"],
        help="Image normalization mode (auto fixes dark infographic headers)",
    )
    p.add_argument("--upscale", type=float, default=1.0, help="Lanczos scale factor before OCR (e.g. 1.5 for small text)")
    p.add_argument("--max-dim", type=int, default=0, help="Downscale images larger than N px for bulk throughput")
    p.add_argument("-w", "--workers", type=int, default=max(1, (os.cpu_count() or 4)), help="Parallel CPU workers")
    p.add_argument("-r", "--recursive", action="store_true", help="Scan folders recursively")
    p.add_argument("--resume", action="store_true", help="Resume interrupted lakh-scale batch via checkpoint file")
    p.add_argument("--per-image", action="store_true", help="Also write a .txt/.md sidecar file beside every image")
    p.add_argument("--downloads", action="store_true", help="Scan Android /storage/emulated/0/Download")
    p.add_argument("--screenshots", action="store_true", help="Scan Android /storage/emulated/0/Pictures/Screenshots")
    p.add_argument("--whatsapp", action="store_true", help="Scan Android /storage/emulated/0/Pictures/WhatsApp")
    p.add_argument("--limit", type=int, default=0, help="Max images to process (0 = unlimited)")
    p.add_argument("-q", "--quiet", action="store_true", help="Suppress progress logs")
    return p


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    if not args.inputs and not (args.downloads or args.screenshots or args.whatsapp):
        parser.print_help()
        return 1

    paths = collect_image_paths(
        args.inputs,
        recursive=args.recursive,
        from_downloads=args.downloads,
        from_screenshots=args.screenshots,
        from_whatsapp=args.whatsapp,
        limit=args.limit,
    )
    if not paths:
        print("No supported images found.", file=sys.stderr)
        return 2

    cfg = OCRConfig(
        lang=args.lang,
        psm=args.psm,
        fast=args.fast,
        preprocess=args.preprocess,
        upscale=args.upscale,
        max_dim=args.max_dim,
        workers=args.workers,
        recursive=args.recursive,
        resume=args.resume,
        per_image=args.per_image,
        out_format=args.format,
        quiet=args.quiet,
    )
    out_path = Path(args.out).expanduser() if args.out else None
    base_dir = Path(args.inputs[0]).expanduser() if len(args.inputs) == 1 and os.path.isdir(args.inputs[0]) else None
    stats = run_batch(paths, cfg, out_path=out_path, base_dir=base_dir)
    if not args.quiet:
        print(
            f"✓ OCR complete: {stats['processed']} images in {stats['elapsed_sec']}s "
            f"({stats['imgs_per_sec']} img/s, errors={stats['errors']}, skipped={stats['skipped_resumed']})"
            + (f" -> {stats['out_path']}" if stats["out_path"] else ""),
            file=sys.stderr,
        )
    return 0 if stats["errors"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
