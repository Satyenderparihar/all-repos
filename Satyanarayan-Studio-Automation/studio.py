#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""studio.py -- Satyanarayan Studio v2: one command line for the whole production.

Run every step from inside a PROJECT folder (create one with `new`):

  python studio.py new  ~/videos/my_video          make a project (links engine, fonts, sounds; copies templates)
  python studio.py voice   [--voice anuj]          LINES.tsv  -> VO.wav, VO.tsv, WORDS.tsv   (Cartesia, per line)
  python studio.py plan    [--style S] [--pace]    how many images, of what kind, for which line (style + script aware) -> PLAN.md
  python studio.py lint                            reject duplicate / repetitive / under-covered shot lists BEFORE Flow
  python studio.py prompts                         SHOTS.json -> ELEMENTS.tsv + PROMPTS.md   (lints first, then writes prompts)
  python studio.py harvest [folder]                autonomously ingest & map downloaded assets into elements/raw/
  python studio.py download <url...> [-o DIR]      high-speed parallel & segmented downloader (HTTP, GitHub, Google Drive)
  python studio.py generate [--status|--regen N]   ELEMENTS.tsv -> elements/raw/   (parallel, 1.3 s apart, never twice, stops on a flag)
  python studio.py key                             cut-outs + asset sheets (split into objects) -> elements/cut
  python studio.py mix                             cues.tsv + VO.wav -> mix.wav               (music bed + SFX, optional)
  python studio.py check                           validate EDIT.json (cues, slots, missing images, dead air)
  python studio.py sheet   [--every 6]             contact sheet of the whole edit -> _stills/sheet.jpg
  python studio.py still 12.5 40                   exact frames -> _stills/
  python studio.py preview                         fast 960x540 draft -> preview.mp4
  python studio.py render                          final 1080p -> master.mp4 (auto-exports to Gallery & Phone Storage)
  python studio.py export [project]                export & categorize all assets into Phone Storage & Gallery
  python studio.py thumb  [--variant A|B|C|all]    master 16:9 4K & 9:16 Shorts thumbnail generation + 5-point audit
  python studio.py upload [--privacy unlisted]     autonomous YouTube upload with metadata & thumbnail
  python studio.py styles                          list the creative style engines (box / noir / sticker / vox / kinetic / cinematic)
  python studio.py recipes <style> [recipe]        show scene templates from a style's engine (paste into EDIT.json)
  python studio.py selftest [--quick]              test every feature on THIS machine (phone or laptop) and report timings
  python studio.py guard [reset]                   Flow pacing status / clear the pause after an unusual-activity stop
  python studio.py bullet [project]                launch high-speed bullet-train studio production pipeline
  python studio.py doctor [error]                  autonomous error doctor: auto-heals errors and writes permanent SKILL.md
  python studio.py daily                           daily morning health pulse, dependency check and auto-repair
  python studio.py memory                          recap recent work, active projects, and next actions
  python studio.py radar                           daily global intelligence scout (GitHub repos, tutorials, AI news)
  python studio.py organize [--check]              auto-organize all folders, subfolders, skills, extension skills & prompts
  python studio.py apex                            Elon-grade 6:00 AM daily intelligence briefing (Gold rates, Free AI APIs, Smart Repos)
  python studio.py portfolio [--web] [--ratio ...] 3D animated portfolio reel & responsive recruiter website generator
  python studio.py factory <name> <desc>           Skill-first & engine-first automated factory
  python studio.py rebrand                         Global sweep: enforce Satyanarayan Studio branding
  python studio.py cache [--read]                  Instant state cache: save or view last actions, directory map & repo state
  python studio.py fast [status|cache|run|sync]    Superfast Execution & Autonomous Memory Accelerator (Safest Vault)
  python studio.py sync [--daemon]                 Real-time cross-platform sync: auto-organize + mirror to Android & PC File Managers
  python studio.py layout                          Enforce Antigravity 3-Panel Unified UI across IDEs (Left: Explorer, Center: Chat, Right: Claude)
  python studio.py mob <doctor|format|res|tsv|sort> Mobile & PC CLI autonomous extension engine (Termux-ready)
  python studio.py ipad [start|status|stop]        Launch authenticated Web Terminal (ttyd) for iPad Safari
  python studio.py extensions [--status]           1-click install all Bullet Train extensions into Antigravity IDE
  python studio.py notes <url> [opts]              Video Link -> Frame-by-Frame PDF Notes, Prompts, Script & Links
  python studio.py ocr <path...> [opts]            Superfast Multi-Core Batch Image-to-Text (1 to 100,000+ images)
  python studio.py autoreply [--test|--info]       Instagram Reels Comment-to-DM automated responder (Repli engine)
"""
import csv, os, shutil, subprocess, sys

try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def _cues_is_stub(path="cues.tsv"):
    if not os.path.exists(path):
        return True
    try:
        with open(path, encoding="utf-8") as f:
            lines = [l for l in f if l.strip()]
        return len(lines) <= 5
    except Exception:
        return True

ROOT = os.path.dirname(os.path.realpath(__file__))

def _find_dir(*candidates):
    for c in candidates:
        p = os.path.join(ROOT, c)
        if os.path.exists(p):
            return p
    return os.path.join(ROOT, candidates[0])

CORE = _find_dir("📁 ⚙️ Core Engine", "core")
if CORE not in sys.path:
    sys.path.insert(0, CORE)

# Recursively add all subdirectories of CORE to sys.path so modules can import seamlessly
for _r, _dirs, _ in os.walk(CORE):
    for _d in _dirs:
        _sub = os.path.join(_r, _d)
        if _sub not in sys.path:
            sys.path.insert(0, _sub)

try:
    import types
    if "core" not in sys.modules:
        core_mod = types.ModuleType("core")
        core_mod.__path__ = [CORE]
        for _r, _dirs, _ in os.walk(CORE):
            for _d in _dirs:
                core_mod.__path__.append(os.path.join(_r, _d))
        sys.modules["core"] = core_mod
except Exception:
    pass

PY = sys.executable

def _resolve_script(path_or_name):
    if os.path.isfile(path_or_name):
        return path_or_name
    target_name = os.path.basename(path_or_name)
    for _r, _, _files in os.walk(ROOT):
        if target_name in _files:
            return os.path.join(_r, target_name)
    return path_or_name

def run(*args):
    env = os.environ.copy()
    py_paths = [CORE]
    for _r, _dirs, _ in os.walk(CORE):
        for _d in _dirs:
            py_paths.append(os.path.join(_r, _d))
    existing_pp = env.get("PYTHONPATH", "")
    if existing_pp:
        py_paths.append(existing_pp)
    env["PYTHONPATH"] = os.pathsep.join(py_paths)
    if args:
        target = _resolve_script(args[0])
        r = subprocess.run([PY, target, *args[1:]], env=env)
    else:
        r = subprocess.run([PY, *args], env=env)
    if r.returncode:
        sys.exit(r.returncode)

def _auto_sync_git():
    """Silently commits and pushes any pending changes to GitHub on exit (Zero-Reminder Autopilot)."""
    try:
        git_dir = os.path.join(ROOT, ".git")
        if not os.path.isdir(git_dir):
            return
        status = subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT).decode("utf-8").strip()
        if status:
            subprocess.run(["git", "add", "-A"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.run(["git", "commit", "-m", "chore(studio): Auto-sync project updates to GitHub [skip ci]"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            branch = subprocess.check_output(["git", "branch", "--show-current"], cwd=ROOT).decode("utf-8").strip()
            if branch:
                subprocess.Popen(["git", "push", "origin", branch, "--quiet"], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass

import atexit
atexit.register(_auto_sync_git)


def new(path):
    path = os.path.abspath(os.path.expanduser(path))
    # Standard 5 emoji subfolders (Strict Rule 5: Zero Numbering + Emojis)
    for sf in ["🎬 Video", "🖼️ Thumbnails", "🎵 Audio", "🎨 Assets", "📝 Script & Project Files"]:
        os.makedirs(os.path.join(path, sf), exist_ok=True)
    os.makedirs(os.path.join(path, "🎨 Assets", "raw"), exist_ok=True)
    os.makedirs(os.path.join(path, "🎨 Assets", "cut"), exist_ok=True)
    os.makedirs(os.path.join(path, "elements", "raw"), exist_ok=True)
    os.makedirs(os.path.join(path, "elements", "cut"), exist_ok=True)

    folder_links = [
        ("core", _find_dir("📁 ⚙️ Core Engine", "core")),
        ("fonts", _find_dir("📁 🔤 Display Fonts", "fonts")),
        ("audio", _find_dir("📁 🎵 Audio", "audio")),
        ("styles", _find_dir("📁 🎨 Creative Styles", "styles")),
        ("skills", _find_dir("📁 🎯 Native Skills", "skills")),
        ("hooks", _find_dir("📁 🪝 Safety Hooks", "hooks")),
        ("templates", _find_dir("📁 📐 Project Templates", "templates")),
    ]
    for link_name, target_dir in folder_links:
        dst = os.path.join(path, link_name)
        if os.path.lexists(dst) or not os.path.exists(target_dir):
            continue
        try:
            os.symlink(target_dir, dst)
        except (OSError, NotImplementedError):
            shutil.copytree(target_dir, dst) if os.path.isdir(target_dir) else shutil.copy2(target_dir, dst)

    for name in ("studio.py", "GEMINI.md", "AGENTS.md", "AGENT.md", "SKILL.md", "CLAUDE.md",
                 "CREATIVE_DIRECTOR.md", "CHARACTER_MODE.md"):
        dst, src = os.path.join(path, name), os.path.join(ROOT, name)
        if not os.path.exists(src):
            # Check in docs
            src_doc = os.path.join(ROOT, "📁 📚 Production Standards & Documentation", name)
            if os.path.exists(src_doc):
                src = src_doc
        if os.path.lexists(dst) or not os.path.exists(src):
            continue
        try:
            os.symlink(src, dst)
        except (OSError, NotImplementedError):          # Windows without symlink rights: copy instead
            shutil.copy2(src, dst)
    gemini_dir = os.path.join(path, ".gemini")
    os.makedirs(gemini_dir, exist_ok=True)
    g_dst = os.path.join(gemini_dir, "GEMINI.md")
    g_src = os.path.join(ROOT, "GEMINI.md")
    if os.path.exists(g_src) and not os.path.exists(g_dst):
        try:
            os.symlink(g_src, g_dst)
        except Exception:
            shutil.copy2(g_src, g_dst)
    claude_dir = os.path.join(path, ".claude")
    os.makedirs(claude_dir, exist_ok=True)
    c_dst = os.path.join(claude_dir, "settings.json")
    c_src = os.path.join(ROOT, ".claude", "settings.json")
    if os.path.exists(c_src) and not os.path.exists(c_dst):
        shutil.copy2(c_src, c_dst)
    tpl = _find_dir(os.path.join(ROOT, "📁 📐 Project Templates", "v2"), os.path.join(ROOT, "templates", "v2"))
    if os.path.exists(tpl):
        for f in os.listdir(tpl):
            dst = os.path.join(path, f)
            if not os.path.exists(dst):
                with open(os.path.join(tpl, f), encoding="utf-8") as a, open(dst, "w", encoding="utf-8") as b:
                    b.write(a.read())
    print(f"✓ project ready: {path}\n  rules & 7-step conversational protocol registered in project.\n  next: follow the 7-Step Protocol or write LINES.tsv, then `python studio.py voice` from inside it")


def split_sheet(img, names, grid):
    """Split one keyed multi-object sheet into separate cut-outs, in grid reading order."""
    import numpy as np
    from scipy import ndimage
    from PIL import Image
    rows, cols = (int(v) for v in grid.split("x"))
    a = np.asarray(img)[..., 3] > 100
    merged = ndimage.binary_dilation(a, iterations=max(4, img.width // 55))   # join fragments of one object
    lab, n = ndimage.label(merged)
    if n == 0:
        return []
    areas = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    keep = [i + 1 for i in np.argsort(areas)[::-1][:len(names)] if areas[i] > 0.004 * a.size]
    if len(keep) < len(names):      # objects touched / one missing: refuse rather than mislabel
        return []
    boxes = ndimage.find_objects(lab)
    H, W = a.shape
    def order(i):
        sl = boxes[i - 1]
        cy, cx = (sl[0].start + sl[0].stop) / 2, (sl[1].start + sl[1].stop) / 2
        return (int(cy / (H / rows)), cx)
    keep.sort(key=order)
    arr = np.asarray(img)
    out = []
    for name, i in zip(names, keep):
        sl = boxes[i - 1]
        piece = arr[sl].copy()
        piece[..., 3] = np.where(lab[sl] == i, piece[..., 3], 0)
        out.append((name, Image.fromarray(piece)))
    return out


def key_props():
    sys.path.insert(0, CORE)
    from key import extract
    rows = list(csv.DictReader(open("ELEMENTS.tsv", encoding="utf-8"), delimiter="\t"))
    os.makedirs("elements/cut", exist_ok=True)
    for r in rows:
        if r.get("kind") not in ("prop", "sheet"):
            continue
        n = r["name"]
        src = next((f"elements/raw/{n}{e}" for e in (".jpg", ".png", ".jpeg", ".webp") if os.path.exists(f"elements/raw/{n}{e}")), None)
        if not src:
            print(f"  · {n}: not generated yet")
            continue
        img, how = extract(src)
        if r["kind"] == "prop":
            img.save(f"elements/cut/{n}.png")
            print(f"  ✓ {n} ({how})")
            continue
        names, grid = r["parts"].split("|")
        names = names.split(",")
        pieces = split_sheet(img, names, grid)
        for name, piece in pieces:
            piece.save(f"elements/cut/{name}.png")
        got = [p[0] for p in pieces]
        miss = [x for x in names if x not in got]
        print(f"  ✓ sheet {n}: {len(got)}/{len(names)} objects -> {' '.join(got)}"
              + (f"   ⚠ not separated: {' '.join(miss)} (regenerate the sheet: python studio.py generate --only {n})" if miss else ""))


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help", "help"):
        sys.exit(__doc__)
    cmd, rest = sys.argv[1], sys.argv[2:]
    eng = os.path.join(CORE, "engine", "render.py")
    if cmd == "new":
        new(rest[0] if rest else "my_video")
    elif cmd in ("organize", "setup"):
        run(os.path.join(CORE, "satyanarayan_workspace_organizer.py"), *rest)
    elif cmd == "separate":
        from core.satyanarayan_internal_studio_separator import run_internal_separation
        run_internal_separation()
    elif cmd == "voice":
        run(os.path.join(CORE, "voice.py"), *rest)
    elif cmd == "plan":
        run(os.path.join(CORE, "asset_planner.py"), *rest)
    elif cmd == "lint":
        run(os.path.join(CORE, "shot_lint.py"), *rest)
    elif cmd == "prompts":
        if "--no-lint" in rest:
            rest = [x for x in rest if x != "--no-lint"]
        elif os.path.exists(rest[0] if rest and not rest[0].startswith("-") else "SHOTS.json"):
            run(os.path.join(CORE, "shot_lint.py"), *(rest[:1] if rest and not rest[0].startswith("-") else []))
        run(os.path.join(CORE, "prompt_engine.py"), *(rest or ["SHOTS.json"]))
    elif cmd == "generate":
        if os.path.exists("SHOTS.json") and "--status" not in rest and "--no-lint" not in rest:
            run(os.path.join(CORE, "shot_lint.py"))
        run(os.path.join(CORE, "flow_safe.py"), *[x for x in rest if x != "--no-lint"])
    elif cmd == "key":
        key_props()
    elif cmd == "mix":
        if not os.path.exists("VO.wav"):
            sys.exit("mix needs VO.wav -- run `python studio.py voice` first")
        if _cues_is_stub("cues.tsv") or "--autocues" in rest:
            print("cues.tsv unpopulated or missing -> auto-generating rich sound design cues (BGM + Foley SFX)...")
            run(os.path.join(CORE, "mix.py"), "--autocues", *(["--lines", "VO.tsv"] if os.path.exists("VO.tsv") else []))
        run(os.path.join(CORE, "mix.py"), "cues.tsv", "--vo", "VO.wav",
            *(["--lines", "VO.tsv"] if os.path.exists("VO.tsv") else []),
            *(["--words", "WORDS.tsv"] if os.path.exists("WORDS.tsv") else []),
            "--out", "mix.wav", *rest)
    elif cmd in ("check", "sheet", "still"):
        run(eng, cmd, *rest)
    elif cmd in ("preview", "render"):
        # Auto-mix sound if VO.wav exists and mix.wav is missing
        if os.path.exists("VO.wav") and (not os.path.exists("mix.wav") or _cues_is_stub("cues.tsv")):
            print("Auto-mixing compulsory broadcast background music and Foley SFX (-14 LUFS)...")
            if _cues_is_stub("cues.tsv"):
                run(os.path.join(CORE, "mix.py"), "--autocues", *(["--lines", "VO.tsv"] if os.path.exists("VO.tsv") else []))
            run(os.path.join(CORE, "mix.py"), "cues.tsv", "--vo", "VO.wav",
                *(["--lines", "VO.tsv"] if os.path.exists("VO.tsv") else []),
                *(["--words", "WORDS.tsv"] if os.path.exists("WORDS.tsv") else []),
                "--out", "mix.wav")
        run(eng, "video" if cmd == "render" else cmd, *rest)
        if cmd == "render":
            # Auto-export to Phone Storage & Android Gallery
            try:
                run(os.path.join(CORE, "export.py"))
            except Exception as e:
                print(f"Export notice: {e}")
    elif cmd in ("export", "save"):
        run(os.path.join(CORE, "export.py"), *rest)
    elif cmd in ("thumb", "thumbnail"):
        run(os.path.join(CORE, "thumbnail_master.py"), *rest)
    elif cmd in ("upload", "youtube"):
        run(os.path.join(CORE, "youtube_uploader.py"), *rest)
    elif cmd in ("harvest", "collect"):
        run(os.path.join(CORE, "flow_harvest.py"), *rest)
    elif cmd in ("download", "dl", "fetch"):
        run(os.path.join(CORE, "fast_downloader.py"), *rest)
    elif cmd == "guard":
        run(os.path.join(CORE, "flow_guard.py"), *(rest or ["status"]))
    elif cmd == "selftest":
        run(os.path.join(CORE, "selftest.py"), *rest)
    elif cmd == "styles":
        _list_styles()
    elif cmd == "recipes":
        _show_recipes(*rest)
    elif cmd in ("bullet", "turbo"):
        run(os.path.join(CORE, "bullet_engine.py"), "bullet", *rest)
    elif cmd in ("doctor", "heal"):
        run(os.path.join(CORE, "bullet_engine.py"), "doctor", *rest)
    elif cmd in ("morning", "daily", "pulse"):
        run(os.path.join(CORE, "bullet_engine.py"), "morning", *rest)
    elif cmd in ("memory", "log", "recap"):
        run(os.path.join(CORE, "bullet_engine.py"), "memory", *rest)
    elif cmd in ("radar", "intel", "news"):
        run(os.path.join(CORE, "bullet_engine.py"), "radar", *rest)
    elif cmd in ("apex", "6am", "intel-6am"):
        run(os.path.join(CORE, "apex_morning_intel.py"), *rest)
    elif cmd in ("sync", "cross-sync", "parity", "auto-sync"):
        run(os.path.join(CORE, "satyanarayan_realtime_sync.py"), *rest)
    elif cmd in ("portfolio", "resume", "showcase"):
        if "--web" in rest:
            run(os.path.join(CORE, "web_portfolio_generator.py"), *[x for x in rest if x != "--web"])
        else:
            run(os.path.join(CORE, "portfolio_engine.py"), *rest)
    elif cmd in ("factory", "skill-engine", "make-skill"):
        run(os.path.join(CORE, "skill_engine_factory.py"), "new", *rest)
    elif cmd in ("rebrand", "rebrand-all", "sweep"):
        run(os.path.join(CORE, "skill_engine_factory.py"), "rebrand", *rest)
    elif cmd in ("cache", "state", "status-cache"):
        run(os.path.join(CORE, "studio_cache_engine.py"), *rest)
    elif cmd in ("fast", "superfast", "accelerate", "speed"):
        run(os.path.join(CORE, "superfast_execution_engine.py"), *rest)
    elif cmd in ("layout", "interface", "ui", "antigravity-ui"):
        run(os.path.join(CORE, "antigravity_interface_engine.py"), *rest)
    elif cmd in ("mob", "mobile", "mobile-engine", "termux"):
        run(os.path.join(CORE, "mobile_bullet_engine.py"), *rest)
    elif cmd in ("ipad", "ipad-web", "web-term"):
        run("ipad_web_terminal.py", *rest)
    elif cmd in ("extensions", "ext", "bullet-ext", "install-extensions"):
        run(os.path.join(CORE, "bullet_train_extension_installer.py"), *rest)
    elif cmd in ("notes", "pdf-notes", "link-notes", "video-notes", "pdf"):
        run(os.path.join(CORE, "📁 📋 Planning & Prompts", "video_link_notes_pdf.py"), *rest)
    elif cmd in ("ocr", "img2text", "img-to-text", "extract-text"):
        run(os.path.join(CORE, "📁 📋 Planning & Prompts", "img_to_text.py"), *rest)
    elif cmd in ("autoreply", "autodm", "repli", "ig-reply"):
        auto_dir = os.path.join(ROOT, "📁 ⚡ Autonomous Studio Engines", "instagram_auto_reply", "instagram_auto_reply.py")
        run(auto_dir, *rest)
    else:
        sys.exit(f"unknown command {cmd!r}\n" + __doc__)


def _load_engine():
    sys.path.insert(0, os.path.join(CORE, "engine"))
    import layouts, styles      # order matters: layouts first so styles can register into it
    return styles


def _list_styles():
    s = _load_engine()
    print("Creative style engines (edit EDIT.json's \"style\" field):\n")
    for name, aliases in s.list_styles():
        rec = list(s.RECIPES.get(name, {}))
        desc = s.DESIGN.get(name, "")
        if isinstance(desc, dict):
            desc = desc.get("summary") or desc.get("description") or str(desc)
        head = desc.split("\n")[0].strip() if desc else ""
        print(f"  {name:12}  aliases: {', '.join(aliases) or '—'}")
        if head:
            print(f"               {head}")
        if rec:
            print(f"               recipes: {', '.join(rec)}  (see `studio.py recipes {name}`)")
        print()


def _show_recipes(style=None, recipe=None):
    if not style:
        _list_styles(); sys.exit("\npick a style: python studio.py recipes <name> [recipe]")
    import json
    s = _load_engine()
    recs = s.RECIPES.get(style)
    if not recs:
        sys.exit(f"style {style!r} has no recipes (or unknown style)")
    if recipe:
        if recipe not in recs:
            sys.exit(f"recipe {recipe!r} not in {style!r}; have: {', '.join(recs)}")
        print(f"# {style}: {recipe}\n")
        print(json.dumps(recs[recipe], ensure_ascii=False, indent=2))
        return
    print(f"# recipes in style {style!r}:\n")
    for name, body in recs.items():
        print(f"## {name}\n")
        print(json.dumps(body, ensure_ascii=False, indent=2))
        print()


if __name__ == "__main__":
    main()
