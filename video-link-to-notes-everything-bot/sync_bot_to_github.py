#!/usr/bin/env python3
"""
Auto-backup safe Telegram bot code to Satyenderparihar/all-repos/video-link-to-notes-everything-bot/
using GitHub Git Data API (zero 2.1 GB clone, strict secret check, instant skip if unchanged).
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

BOT_DIR = pathlib.Path(__file__).resolve().parent
SKILL_FILE = pathlib.Path(
    os.environ.get(
        "SKILL_PATH",
        "/data/user/0/ai.antialp/files/home/projects/video-link-to-notes-everything/SKILL.md",
    )
)
TMPDIR = BOT_DIR / "tmp"
TMPDIR.mkdir(parents=True, exist_ok=True)
HASH_FILE = TMPDIR / "last_backup_sha256.txt"

REPO = os.environ.get("GITHUB_ASSETS_REPO", "Satyenderparihar/all-repos").strip()
BRANCH = os.environ.get("GITHUB_ASSETS_BRANCH", "main").strip()
DEST = "video-link-to-notes-everything-bot"

SECRET_RE = re.compile(r"(gh[pous]_[A-Za-z0-9_]{10,}|[0-9]{8,12}:AA[A-Za-z0-9_-]{20,})")


def _load_env_token() -> str:
    env_file = BOT_DIR / ".env"
    if not env_file.exists():
        return ""
    for ln in env_file.read_text(encoding="utf-8", errors="ignore").splitlines():
        if ln.strip().startswith("BOT_TOKEN="):
            return ln.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def _gh_api(endpoint: str, method: str = "GET", payload: dict | None = None) -> dict:
    gh_bin = shutil.which("gh")
    if not gh_bin:
        raise RuntimeError("gh CLI not found")
    cmd = [gh_bin, "api", "-X", method, endpoint]
    if payload is not None:
        cmd.extend(["--input", "-"])
        p = subprocess.run(
            cmd,
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            timeout=60,
        )
    else:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        raise RuntimeError(f"gh api {method} {endpoint} failed: {p.stderr[:250]}")
    return json.loads(p.stdout) if p.stdout.strip() else {}


def main() -> int:
    if not REPO or not shutil.which("gh"):
        print("[auto-backup] Skipped (missing repo config or gh CLI).")
        return 0

    candidates: list[tuple[str, pathlib.Path, str]] = [
        ("bot.py", BOT_DIR / "bot.py", "100755"),
        ("start.sh", BOT_DIR / "start.sh", "100755"),
        ("sync_bot_to_github.py", BOT_DIR / "sync_bot_to_github.py", "100755"),
        (".env.example", BOT_DIR / ".env.example", "100644"),
        ("README.md", BOT_DIR / "README.md", "100644"),
        (".gitignore", BOT_DIR / ".gitignore", "100644"),
        ("SKILL.md", SKILL_FILE, "100644"),
    ]

    env_tok = _load_env_token()
    hasher = hashlib.sha256()
    items: list[tuple[str, str, bytes]] = []

    for rel, path, mode in candidates:
        if not path.exists():
            continue
        txt = path.read_text(encoding="utf-8", errors="ignore")
        if env_tok and env_tok in txt:
            print(f"[auto-backup] ABORT: BOT_TOKEN found inside {rel}!", file=sys.stderr)
            return 1
        if SECRET_RE.search(txt):
            print(f"[auto-backup] ABORT: Secret pattern matched in {rel}!", file=sys.stderr)
            return 1
        data = txt.encode("utf-8")
        hasher.update(rel.encode("utf-8"))
        hasher.update(data)
        items.append((f"{DEST}/{rel}", mode, data))

    digest = hasher.hexdigest()
    if HASH_FILE.exists() and HASH_FILE.read_text(encoding="utf-8").strip() == digest:
        print("[auto-backup] No code changes since last backup — skipped.")
        return 0

    tree_entries = []
    for repo_path, mode, data in items:
        blob = _gh_api(
            f"repos/{REPO}/git/blobs",
            "POST",
            {"content": base64.b64encode(data).decode("ascii"), "encoding": "base64"},
        )
        tree_entries.append(
            {"path": repo_path, "mode": mode, "type": "blob", "sha": blob["sha"]}
        )

    ref = _gh_api(f"repos/{REPO}/git/ref/heads/{BRANCH}")
    parent_sha = ref["object"]["sha"]
    parent_commit = _gh_api(f"repos/{REPO}/git/commits/{parent_sha}")
    new_tree = _gh_api(
        f"repos/{REPO}/git/trees",
        "POST",
        {"base_tree": parent_commit["tree"]["sha"], "tree": tree_entries},
    )
    new_commit = _gh_api(
        f"repos/{REPO}/git/commits",
        "POST",
        {
            "message": f"chore(bot): auto-backup {DEST} ({len(items)} files)",
            "tree": new_tree["sha"],
            "parents": [parent_sha],
        },
    )
    _gh_api(
        f"repos/{REPO}/git/refs/heads/{BRANCH}",
        "PATCH",
        {"sha": new_commit["sha"], "force": False},
    )
    HASH_FILE.write_text(digest, encoding="utf-8")
    print(f"[auto-backup] Backed up {len(items)} files -> {REPO}/{DEST}/ ({new_commit['sha'][:8]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
