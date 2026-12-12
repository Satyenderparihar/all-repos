#!/usr/bin/env bash
# ==============================================================================
#  Satyanarayan Studio — Turnkey 1-Click Universal Installer (Mobile & Unix)
# ==============================================================================
set -e

echo "=============================================================================="
echo "  SATYANARAYAN STUDIO — UNIVERSAL 1-CLICK ALL-IN-ONE INSTALLER"
echo "  (PC & Mobile Parity Engine)"
echo "=============================================================================="
echo ""

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PYTHON_CMD="python3"
if ! command -v python3 >/dev/null 2>&1; then
    PYTHON_CMD="python"
fi

if ! command -v "$PYTHON_CMD" >/dev/null 2>&1; then
    echo "[-] Python is not installed. Installing core packages..."
    if command -v pkg >/dev/null 2>&1; then
        pkg update -y && pkg install -y python git ffmpeg
    elif command -v apt >/dev/null 2>&1; then
        sudo apt update && sudo apt install -y python3 git ffmpeg
    fi
fi

echo "[*] Launching Universal Python Organizer & Setup Engine..."
"$PYTHON_CMD" "$SCRIPT_DIR/install_studio.py"

echo ""
echo "=============================================================================="
echo "  [SUCCESS] Satyanarayan Studio is 100% Configured & Ready on Mobile/Unix!"
echo "=============================================================================="
echo ""
