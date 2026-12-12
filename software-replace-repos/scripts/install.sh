#!/usr/bin/env bash
# ==============================================================================
# 🚀 1-Click Installer for 7 Free Open-Source SaaS Replacements
# Works on: Linux, macOS, and Android (Termux)
# ==============================================================================

set -e

echo "======================================================================"
echo "  🚀 Satyanarayan Studio: 7 Free Open-Source SaaS Replacements Setup"
echo "======================================================================"

echo "[1/3] Initializing and updating all 7 submodules..."
git submodule update --init --recursive --depth 1

echo "[2/3] Checking environment dependencies..."
for cmd in git python3 node; do
    if command -v $cmd >/dev/null 2>&1; then
        echo "  ✓ $cmd is installed: $(command -v $cmd)"
    else
        echo "  ⚠️ $cmd is not installed."
    fi
done

echo "[3/3] All submodules are ready!"
echo ""
echo "Available tools in this suite:"
echo "  1. AppFlowy       - Replace Notion (cd AppFlowy)"
echo "  2. Cap            - Replace Loom (cd Cap)"
echo "  3. VoiceStudio    - Replace ElevenLabs (cd VoiceStudio)"
echo "  4. open-seo       - Replace Semrush / Ahrefs (cd open-seo)"
echo "  5. cal.com        - Replace Calendly (cd cal.com)"
echo "  6. open-higgsfield- Replace Higgsfield AI (cd open-higgsfield)"
echo "  7. OpenWhisper    - Replace Wispr Flow (cd OpenWhisper)"
echo ""
echo "Setup complete! Refer to README.md for tool-specific launch commands."
