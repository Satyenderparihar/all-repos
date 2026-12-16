#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bullet_train_extension_installer.py -- Full Auto-Pilot Extension Suite for Antigravity IDE.

Installs and configures the complete power extension suite (including CodeRabbit,
Ralph Loop for Antigravity, Roo Code, Cline, and Studio tools) directly into Antigravity IDE.
Handles both OpenVSX and Microsoft Marketplace fallbacks seamlessly.

Usage:
    python3 studio.py extensions
    python3 studio.py extensions --status
"""

import gzip
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

APP_PATH = Path("/Applications/Antigravity IDE.app")
CLI_BIN = APP_PATH / "Contents/Resources/app/bin/antigravity-ide"
LOCAL_BIN_DIR = Path.home() / ".local/bin"
SETTINGS_PATH = Path.home() / "Library/Application Support/Antigravity IDE/User/settings.json"

ALL_EXTENSIONS = [
    # AI & Code Assistance
    {"id": "github.copilot", "name": "GitHub Copilot", "desc": "AI pair programmer"},
    {"id": "codeium.codeium", "name": "Codeium", "desc": "Free Copilot alternative"},
    {"id": "continue.continue", "name": "Continue", "desc": "Open-source AI code assistant"},
    {"id": "saoudrizwan.claude-dev", "name": "Cline (Claude Dev)", "desc": "Autonomous coding agent"},
    {"id": "visualstudioexptteam.vscodeintellicode", "name": "IntelliCode", "desc": "AI-assisted completions"},
    {"id": "aaronmarks.vscode-tiktoken", "name": "Tiktoken", "desc": "AI prompt token counter"},
    {"id": "seatonjiang.vscode-token-count", "name": "Token Count", "desc": "Selected text API token meter"},

    # Autonomous AI Agent Extensions
    {"id": "sourcegraph.cody-ai", "name": "Cody AI Agent", "desc": "Multi-file codebase intelligence agent"},
    {"id": "phind.phind", "name": "Phind AI", "desc": "In-IDE search and debugging AI agent"},
    {"id": "bito.bito", "name": "Bito AI", "desc": "Fast code generation and explainer agent"},
    {"id": "meshintelligenttechnologiesinc.pieces-vscode", "name": "Pieces for Developers", "desc": "AI snippet capture, tagging & memory agent"},
    {"id": "github.copilot-chat", "name": "GitHub Copilot Chat", "desc": "Context-aware Copilot workspace chat agent"},

    # Diagnostics, Errors & Auto-Fix
    {"id": "usernamehw.errorlens", "name": "Error Lens", "desc": "Inline error/warning diagnostics"},
    {"id": "charliermarsh.ruff", "name": "Ruff", "desc": "Blazing fast Python linter & fixer"},
    {"id": "dbaeumer.vscode-eslint", "name": "ESLint", "desc": "JavaScript/TypeScript linter auto-fix"},
    {"id": "esbenp.prettier-vscode", "name": "Prettier", "desc": "Code formatter"},
    {"id": "ms-python.black-formatter", "name": "Black Formatter", "desc": "Python code formatter"},
    {"id": "ms-python.isort", "name": "isort", "desc": "Python import sorter"},
    {"id": "streetsidesoftware.code-spell-checker", "name": "Code Spell Checker", "desc": "Spelling checker for code"},

    # Automation & File Watchers
    {"id": "pucelle.run-on-save", "name": "Run on Save", "desc": "Trigger commands on file save"},
    {"id": "appulate.filewatcher", "name": "File Watcher", "desc": "Run actions on file changes"},
    {"id": "formulahendry.code-runner", "name": "Code Runner", "desc": "Run code snippets or scripts"},
    {"id": "ritwickdey.liveserver", "name": "Live Server", "desc": "Local development live reload server"},

    # Navigation & Multi-Cursor
    {"id": "patbenatar.advanced-new-file", "name": "Advanced New File", "desc": "Fast keyboard file creation"},
    {"id": "formulahendry.auto-close-tag", "name": "Auto Close Tag", "desc": "Automatically close HTML/XML tags"},
    {"id": "formulahendry.auto-rename-tag", "name": "Auto Rename Tag", "desc": "Synchronous tag renaming"},
    {"id": "alefragnani.bookmarks", "name": "Bookmarks", "desc": "Mark lines and jump quickly"},
    {"id": "alefragnani.project-manager", "name": "Project Manager", "desc": "Organize and switch projects"},

    # Intellisense & Autocomplete
    {"id": "christian-kohler.npm-intellisense", "name": "npm Intellisense", "desc": "Autocompletes npm modules"},
    {"id": "christian-kohler.path-intellisense", "name": "Path Intellisense", "desc": "Autocompletes filenames"},
    {"id": "ionutvmi.path-autocomplete", "name": "Path Autocomplete", "desc": "Path completion in strings"},
    {"id": "steoates.autoimport", "name": "Auto Import", "desc": "Auto import modules in JS/TS/Python"},
    {"id": "bradlc.vscode-tailwindcss", "name": "Tailwind CSS", "desc": "Tailwind CSS autocomplete & linting"},

    # Git & Version Control
    {"id": "eamodio.gitlens", "name": "GitLens", "desc": "Supercharge Git within IDE"},
    {"id": "mhutchie.git-graph", "name": "Git Graph", "desc": "Visual Git branch & commit graph"},
    {"id": "github.vscode-pull-request-github", "name": "GitHub Pull Requests", "desc": "Review PRs inside IDE"},
    {"id": "vivaxy.vscode-conventional-commits", "name": "Conventional Commits", "desc": "Structured git commit messages"},

    # Data, Languages & Scripting
    {"id": "mechatroner.rainbow-csv", "name": "Rainbow CSV", "desc": "Colorized CSV/TSV table editor"},
    {"id": "grapecity.gc-excelviewer", "name": "Excel Viewer", "desc": "View Excel spreadsheets & CSVs"},
    {"id": "mtxr.sqltools", "name": "SQLTools", "desc": "Database manager and query runner"},
    {"id": "humao.rest-client", "name": "REST Client", "desc": "HTTP request runner in editor"},
    {"id": "rangav.vscode-thunder-client", "name": "Thunder Client", "desc": "Lightweight REST API client"},
    {"id": "d3v.pine-script", "name": "Pine Script", "desc": "TradingView Pine script syntax & tools"},
    {"id": "imxeno.mql5", "name": "MQL5", "desc": "MetaTrader 5 MQL5 syntax & highlighting"},
    {"id": "redhat.vscode-yaml", "name": "YAML", "desc": "YAML language support & schema"},
    {"id": "mikestead.dotenv", "name": "DotENV", "desc": ".env syntax highlighting"},
    {"id": "chrmarti.regex", "name": "Regex Previewer", "desc": "Live preview regex matches"},

    # Python & Documentation
    {"id": "donjayamanne.python-environment-manager", "name": "Python Env Manager", "desc": "Manage virtual environments"},
    {"id": "njpwerner.autodocstring", "name": "autoDocstring", "desc": "Generate Python docstrings"},
    {"id": "tushortz.python-extended-snippets", "name": "Python Extended Snippets", "desc": "Rich Python snippets"},
    {"id": "ms-toolsai.jupyter", "name": "Jupyter", "desc": "Jupyter Notebooks support"},

    # Code Visuals, Themes & Aesthetics
    {"id": "pkief.material-icon-theme", "name": "Material Icon Theme", "desc": "Rich file & folder icons"},
    {"id": "zhuangtongfa.material-theme", "name": "One Dark Pro Theme", "desc": "Iconic dark editor theme"},
    {"id": "aaron-bond.better-comments", "name": "Better Comments", "desc": "Human-friendly colored comments"},
    {"id": "oderwat.indent-rainbow", "name": "Indent Rainbow", "desc": "Colorizes indentation steps"},
    {"id": "naumovs.color-highlight", "name": "Color Highlight", "desc": "Highlight web colors in editor"},
    {"id": "kamikillerto.vscode-colorize", "name": "Colorize", "desc": "Instant color visualizer"},
    {"id": "adpyke.codesnap", "name": "CodeSnap", "desc": "Beautiful screenshots of code"},
    {"id": "wix.vscode-import-cost", "name": "Import Cost", "desc": "Display package bundle size inline"},

    # Markdown & Previews
    {"id": "shd101wyy.markdown-preview-enhanced", "name": "Markdown Preview Enhanced", "desc": "Interactive markdown preview"},
    {"id": "yzhang.markdown-all-in-one", "name": "Markdown All in One", "desc": "Keyboard shortcuts & table formatting"},
    {"id": "simonsiefke.svg-preview", "name": "SVG Preview", "desc": "Live SVG viewer and editor"},
    {"id": "techer.open-in-browser", "name": "Open in Browser", "desc": "1-click open HTML in browser"},

    # Productivity & Text Manipulation
    {"id": "wmaurer.change-case", "name": "Change Case", "desc": "Convert naming formats"},
    {"id": "yatki.vscode-surround", "name": "Surround", "desc": "Surround code snippets"},
    {"id": "quicktype.quicktype", "name": "Quicktype", "desc": "Generate types and models from JSON"},
    {"id": "geddski.macros", "name": "Macros", "desc": "Record and replay command macros"},
    {"id": "codeandstuff.vscode-navigate-edit-history", "name": "Navigate Edit History", "desc": "Jump back and forth through edit history"},
    {"id": "tyriar.sort-lines", "name": "Sort Lines", "desc": "Sort lines of text alphabetically/naturally"},
    {"id": "mitchdenny.ecdc", "name": "Encode/Decode", "desc": "Base64, URL, HTML, MD5 encoder/decoder"},

    # File Utils, Docs, Diff & Database
    {"id": "sleistner.vscode-fileutils", "name": "File Utils", "desc": "Fast keyboard file manipulation"},
    {"id": "mintlify.document", "name": "Mintlify Doc Writer", "desc": "AI documentation writer"},
    {"id": "qcz.text-power-tools", "name": "Text Power Tools", "desc": "Advanced text manipulation tools"},
    {"id": "ryu1kn.partial-diff", "name": "Partial Diff", "desc": "Diff partial text selections"},
    {"id": "ziyasal.vscode-open-in-github", "name": "Open in GitHub", "desc": "1-click jump to GitHub source"},
    {"id": "cweijan.vscode-database-client2", "name": "Database Client", "desc": "SQL & database viewer/editor"},
    {"id": "davidanson.vscode-markdownlint", "name": "markdownlint", "desc": "Markdown style and lint checker"},
    {"id": "shardulm94.trailing-spaces", "name": "Trailing Spaces", "desc": "Highlight and trim trailing spaces"},

    # AI Skills, Prompts & Extreme Performance
    {"id": "rooveterinaryinc.roo-cline", "name": "Roo Cline", "desc": "Autonomous agent with MCP custom skills"},
    {"id": "nikitakunevich.snippet-creator", "name": "Snippet Creator", "desc": "1-click instant code snippets"},
    {"id": "jinkysimond.promptfoo", "name": "Promptfoo", "desc": "AI prompt accuracy and speed evaluator"},
    {"id": "danielsanmedium.dscodegpt", "name": "CodeGPT", "desc": "Custom AI agents trainer and chat"},
    {"id": "vspacecode.vspacecode", "name": "VSpaceCode", "desc": "Fast keyboard-only navigation"},
    {"id": "bodil.file-browser", "name": "File Browser", "desc": "Lightweight keyboard file switching"},
    {"id": "chakrounanas.turbo-console-log", "name": "Turbo Console Log", "desc": "Instant variable logging"},
    {"id": "dbankier.vscode-quick-select", "name": "Quick Select", "desc": "Smart code block selection"},
    {"id": "mutantdino.resourcemonitor", "name": "Resource Monitor", "desc": "Status bar CPU and RAM monitor"},

    # Logs, Productivity & Tracking
    {"id": "gruntfuggly.todo-tree", "name": "Todo Tree", "desc": "Show TODO/FIXME tags in tree view"},
    {"id": "wayou.vscode-todo-highlight", "name": "TODO Highlight", "desc": "Highlight TODO and FIXME words"},
    {"id": "emilast.logfilehighlighter", "name": "Log File Highlighter", "desc": "Syntax colors for log files"},
    {"id": "ibm.output-colorizer", "name": "Output Colorizer", "desc": "Colorize terminal and build logs"},
    {"id": "wakatime.vscode-wakatime", "name": "WakaTime", "desc": "Automatic coding time metrics"},
    {"id": "xyz.local-history", "name": "Local History", "desc": "30-day file revision history"},
    {"id": "ms-azuretools.vscode-docker", "name": "Docker", "desc": "Manage containers and images"},
    {"id": "ms-vsliveshare.vsliveshare", "name": "Live Share", "desc": "Real-time collaborative editing"},

    # Antigravity 90% Power Unlock Plugins (Ralph Loop & CodeRabbit)
    {"id": "alexj11324.ralph-loop-for-antigravity-updated", "name": "Ralph Loop for Antigravity (Updated)", "desc": "Autonomous iterative PRD loop with crash recovery and multi-model fallbacks"},
    {"id": "coderabbit.coderabbit-vscode", "name": "CodeRabbit", "desc": "Real-time AI code reviews and security checks on uncommitted changes"},
]


def ensure_cli_symlinks():
    LOCAL_BIN_DIR.mkdir(parents=True, exist_ok=True)
    if CLI_BIN.exists():
        for alias in ["antigravity-ide", "code"]:
            link = LOCAL_BIN_DIR / alias
            if not link.exists() or link.resolve() != CLI_BIN.resolve():
                try:
                    if link.is_symlink() or link.exists():
                        link.unlink()
                    link.symlink_to(CLI_BIN)
                except Exception:
                    pass


def get_installed_extensions():
    cli = str(CLI_BIN) if CLI_BIN.exists() else "antigravity-ide"
    try:
        proc = subprocess.run([cli, "--list-extensions"], capture_output=True, text=True, timeout=15)
        lines = [line.strip().lower() for line in proc.stdout.splitlines() if line.strip() and not line.startswith("[") and not line.startswith("FATAL")]
        return set(lines)
    except Exception:
        return set()


def _resolve_openvsx_vsix_url(pub: str, name: str):
    """Query Open VSX Registry for the latest .vsix download URL."""
    try:
        api_url = f"https://open-vsx.org/api/{pub}/{name}"
        req = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            meta = json.loads(resp.read().decode("utf-8"))
        dl = meta.get("downloadUrl") or (meta.get("files") or {}).get("download")
        return dl
    except Exception:
        return None


def download_and_install_vsix(ext_id: str) -> bool:
    pub, name = ext_id.split(".", 1)
    tmp_dir = Path(tempfile.gettempdir())
    temp_download = tmp_dir / f"{pub}_{name}.tmp"
    temp_vsix = tmp_dir / f"{pub}_{name}.vsix"

    urls = [
        f"https://marketplace.visualstudio.com/_apis/public/gallery/publishers/{pub}/vsextensions/{name}/latest/vspackage",
    ]
    ovsx_url = _resolve_openvsx_vsix_url(pub, name)
    if ovsx_url:
        urls.insert(0, ovsx_url)  # Prefer Open VSX first for Antigravity IDE compatibility

    try:
        extracted = False
        for url in urls:
            try:
                if temp_download.exists():
                    temp_download.unlink()
                cmd = ["curl", "-sL", "-A", "Mozilla/5.0", url, "-o", str(temp_download)]
                subprocess.run(cmd, timeout=45, check=True)
                if not temp_download.exists() or temp_download.stat().st_size < 100:
                    continue
                with open(temp_download, "rb") as f:
                    header = f.read(4)
                if header[:2] == b"\x1f\x8b":
                    with gzip.open(temp_download, "rb") as gz_in, open(temp_vsix, "wb") as vsix_out:
                        shutil.copyfileobj(gz_in, vsix_out)
                    extracted = True
                    break
                if header[:4] == b"PK\x03\x04":
                    shutil.copyfile(temp_download, temp_vsix)
                    extracted = True
                    break
            except Exception:
                continue

        if not extracted:
            return False

        cli = str(CLI_BIN) if CLI_BIN.exists() else "antigravity-ide"
        res = subprocess.run([cli, "--install-extension", str(temp_vsix)], capture_output=True, text=True, timeout=60)
        return res.returncode == 0
    except Exception:
        return False
    finally:
        if temp_download.exists():
            temp_download.unlink()
        if temp_vsix.exists():
            temp_vsix.unlink()


def install_extension(ext_id: str) -> bool:
    cli = str(CLI_BIN) if CLI_BIN.exists() else "antigravity-ide"
    try:
        res = subprocess.run([cli, "--install-extension", ext_id], capture_output=True, text=True, timeout=45)
        if res.returncode == 0 and "was successfully installed" in res.stdout:
            return True
    except Exception:
        pass
        
    return download_and_install_vsix(ext_id)


def configure_antigravity_settings():
    SETTINGS_PATH.parent.mkdir(parents=True, exist_ok=True)
    settings = {}
    if SETTINGS_PATH.exists():
        try:
            with open(SETTINGS_PATH, "r", encoding="utf-8") as f:
                raw = f.read().strip()
                clean = re.sub(r",\s*([\]}])", r"\1", raw)
                settings = json.loads(clean)
        except Exception:
            settings = {}

    bullet_train_config = {
        "files.autoSave": "afterDelay",
        "files.autoSaveDelay": 1000,
        "editor.formatOnSave": True,
        "editor.codeActionsOnSave": {
            "source.fixAll": "explicit",
            "source.organizeImports": "explicit"
        },
        "[python]": {
            "editor.defaultFormatter": "charliermarsh.ruff",
            "editor.formatOnSave": True
        },
        "errorLens.enabled": True,
        "errorLens.delay": 100,
        "errorLens.messageTemplate": "$message ($source)",
        "code-runner.runInTerminal": True,
        "code-runner.clearPreviousOutput": True,
        "workbench.iconTheme": "material-icon-theme",
        "workbench.colorTheme": "One Dark Pro",
        "todo-tree.general.tags": ["BUG", "TODO", "FIXME", "NOTE", "HACK"],
        "path-autocomplete.excludedItems": {
            "**/.git": True,
            "**/node_modules": True,
            "**/__pycache__": True
        },
        "coderabbit.agentType": "Native",
        "coderabbit.respectGitIgnore": True,
        "coderabbit.completionNotifications": True,
        "ralphLoop.maxIterations": 25,
        "ralphLoop.taskFile": "docs/tasks/PRD.md",
        "ralphLoop.progressFile": "docs/tasks/progress.txt",
        "ralphLoop.enabledBackpressure": True,
        "roo-cline.preventCompletionWithOpenTodos": True,
        "roo-cline.commandExecutionTimeout": 60,
    }

    settings.update(bullet_train_config)
    with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2)


def main():
    total = len(ALL_EXTENSIONS)
    print("=" * 70)
    print(f"⚡ BULLET TRAIN SPEED — {total} POWER EXTENSIONS AUTO-INSTALLER")
    print("=" * 70)

    ensure_cli_symlinks()
    installed = get_installed_extensions()
    
    status_only = "--status" in sys.argv
    installed_count = 0

    to_install = []
    for ext in ALL_EXTENSIONS:
        ext_id = ext["id"].lower()
        if ext_id in installed:
            installed_count += 1
            print(f"  ✅ [ACTIVE]    {ext['name']} ({ext['id']})")
        else:
            to_install.append(ext)
            if status_only:
                print(f"  ⏳ [PENDING]   {ext['name']} ({ext['id']})")

    if not status_only and to_install:
        print(f"\n🚀 Installing {len(to_install)} pending extensions...")
        for ext in to_install:
            print(f"  🔄 Installing {ext['name']} ({ext['id']})...", end="", flush=True)
            ok = install_extension(ext["id"])
            if ok:
                installed_count += 1
                print(" ✅ DONE")
            else:
                print(" ⚠️ Skipped / Unavailable")

    if not status_only:
        print("\n⚙️  Applying Bullet Train Settings (Theme, Icons, Auto-Save, Formatter)...")
        configure_antigravity_settings()
        print("  ✅ settings.json updated with complete Bullet Train preferences!")

    print("\n" + "=" * 70)
    print(f"🚄 RESULT: {installed_count}/{total} Extensions Active in Antigravity IDE!")
    print("=" * 70)


if __name__ == "__main__":
    main()
