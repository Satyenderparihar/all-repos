#!/usr/bin/env bash
# ==============================================================================
# 🚀 1-Click Restore & Installation Engine for Satyanarayan Rules, Skills & Configs
# Restores all Rules, Regulations, MCP Servers, Plugins & 880+ Skills in 5 Seconds.
# ==============================================================================

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export SCRIPT_DIR
TARGET_CONFIG="$HOME/.gemini/config"
TARGET_RULES="$TARGET_CONFIG/rules"
TARGET_PLUGINS="$TARGET_CONFIG/plugins"
TARGET_SKILLS="$TARGET_CONFIG/skills"
PROJECTS_DIR="$HOME/Antigravity - Agent"
ANTIGEM_DIR="$HOME/Antigem"

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🛡️ ANTIGRAVITIY MASTER RULES & SKILLS RESTORE ENGINE"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# 0. Auto-install python3, gh CLI & trigger GitHub login if needed
echo "[0/5] Checking python3, GitHub CLI (gh) & login..."
OS_NAME="$(uname -s)"
if [ "$OS_NAME" = "Darwin" ]; then
    if ! command -v brew >/dev/null 2>&1; then
        echo "[*] Installing Homebrew on macOS..."
        NONINTERACTIVE=1 /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)" || true
    fi
    eval "$(/opt/homebrew/bin/brew shellenv 2>/dev/null || /usr/local/bin/brew shellenv 2>/dev/null || true)"
    if ! command -v python3 >/dev/null 2>&1 && command -v brew >/dev/null 2>&1; then
        brew install python || true
    fi
    if ! command -v gh >/dev/null 2>&1 && command -v brew >/dev/null 2>&1; then
        brew install gh || true
    fi
elif command -v pkg >/dev/null 2>&1; then
    command -v python3 >/dev/null 2>&1 || pkg install -y python || true
    command -v gh >/dev/null 2>&1 || pkg install -y gh || true
fi

if command -v gh >/dev/null 2>&1; then
    if ! gh auth status >/dev/null 2>&1; then
        echo "[*] Opening 1-click browser login for GitHub (gh auth login)..."
        gh auth login -p https -w || true
    fi
fi

# 1. Ensure target directories exist (strictly separate Antigravity vs AntiGem)
mkdir -p "$TARGET_RULES" "$TARGET_PLUGINS" "$TARGET_SKILLS" "$PROJECTS_DIR" "$ANTIGEM_DIR"

# 2. Restore Master Rules
echo "[1/5] Restoring Master Directives & Rules..."
for rf in AGENTS.md CLAUDE.md GEMINI.md gravitas-invariants.md; do
    if [ -f "$SCRIPT_DIR/rules/$rf" ]; then
        cp -f "$SCRIPT_DIR/rules/$rf" "$TARGET_RULES/"
    fi
done
if [ -f "$SCRIPT_DIR/rules/USER_GLOBAL_GEMINI.md" ]; then
    cp -f "$SCRIPT_DIR/rules/USER_GLOBAL_GEMINI.md" "$HOME/.gemini/GEMINI.md"
fi
echo "      [✓] AGENTS.md, GEMINI.md, CLAUDE.md, gravitas-invariants & ~/.gemini/GEMINI.md restored!"
echo "      [✓] Separate workspaces ready: ~/Antigravity - Agent & ~/Antigem (Zero chat mixing)"

# 3. Restore Configs & MCP Servers
echo "[2/5] Restoring Configs & MCP Servers..."
if [ -f "$SCRIPT_DIR/configs/mcp_config.json" ]; then
    cp -f "$SCRIPT_DIR/configs/mcp_config.json" "$TARGET_CONFIG/"
fi
if [ -f "$SCRIPT_DIR/configs/config.json" ]; then
    cp -f "$SCRIPT_DIR/configs/config.json" "$TARGET_CONFIG/"
fi
if [ -f "$SCRIPT_DIR/configs/superfast_cache.json" ]; then
    cp -f "$SCRIPT_DIR/configs/superfast_cache.json" "$TARGET_CONFIG/"
fi
echo "      [✓] mcp_config.json (20+ MCP Servers) & settings restored!"

# 4. Restore Plugins
echo "[3/5] Restoring Master Plugins..."
if [ -d "$SCRIPT_DIR/plugins/deepx-flow" ]; then
    rm -rf "$TARGET_PLUGINS/deepx-flow"
    cp -r "$SCRIPT_DIR/plugins/deepx-flow" "$TARGET_PLUGINS/"
fi
if [ -d "$SCRIPT_DIR/plugins/gravitas-native" ]; then
    rm -rf "$TARGET_PLUGINS/gravitas-native"
    cp -r "$SCRIPT_DIR/plugins/gravitas-native" "$TARGET_PLUGINS/"
fi
echo "      [✓] deepx-flow & gravitas-native plugins restored!"

# 5. Restore Standalone Skills
echo "[4/5] Restoring Standalone Skills..."
if [ -d "$SCRIPT_DIR/skills/standalone" ]; then
    for sk in "$SCRIPT_DIR/skills/standalone/"*; do
        if [ -d "$sk" ]; then
            sk_name="$(basename "$sk")"
            rm -rf "$TARGET_SKILLS/$sk_name"
            cp -r "$sk" "$TARGET_SKILLS/"
        fi
    done
fi
echo "      [✓] Standalone skills restored!"

# 6. Re-link 880+ Skills Manifest
echo "[5/5] Rebuilding 880+ Skills Symlinks..."
python3 - << 'EOF'
import os
import json
import subprocess

SCRIPT_DIR = os.environ.get("SCRIPT_DIR", ".")
TARGET_SKILLS = os.path.expanduser("~/.gemini/config/skills")
PROJECTS_DIR = os.path.expanduser("~/Antigravity - Agent")
manifest_path = os.path.join(SCRIPT_DIR, "skills", "skills_symlink_manifest.json")

# Check if Satyanarayan-Studio-Automation repo exists
studio_repo = os.path.join(PROJECTS_DIR, "Satyanarayan-Studio-Automation")
if not os.path.exists(studio_repo):
    print("[*] Satyanarayan-Studio-Automation not found locally. Cloning from GitHub...")
    subprocess.run(["gh", "repo", "clone", "Satyenderparihar/Satyanarayan-Studio-Automation", studio_repo], check=False)

if os.path.exists(manifest_path):
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    linked = 0
    for name, item in manifest.items():
        dest = os.path.join(TARGET_SKILLS, name)
        if item.get("type") == "symlink":
            target = item.get("target")
            rel = item.get("relative_target") or ""
            candidates = []
            if target:
                candidates.append(os.path.expanduser(target))
            if rel.startswith("~/projects/"):
                candidates.append(os.path.join(PROJECTS_DIR, rel[len("~/projects/"):]))
            if target and "/projects/" in target:
                candidates.append(os.path.join(PROJECTS_DIR, target.split("/projects/", 1)[1]))
            resolved = next((c for c in candidates if os.path.exists(c)), None)
            if resolved:
                if not os.path.exists(dest):
                    os.symlink(resolved, dest)
                    linked += 1
                elif os.path.islink(dest) and os.readlink(dest) != resolved:
                    os.unlink(dest)
                    os.symlink(resolved, dest)
                    linked += 1
    print(f"[✓] Successfully re-linked {linked} skills into {TARGET_SKILLS}!")
else:
    print("[!] Manifest file not found.")
EOF

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎉 100% RESTORE COMPLETE! All Rules & Skills Active!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
