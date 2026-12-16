#!/usr/bin/env bash
set -euo pipefail

OS_NAME="$(uname -s)"
if [ -n "${TERMUX_VERSION:-}" ] || [ -d "/data/data/com.termux" ] || [ -d "/data/user/0/ai.antigem" ]; then
    echo "📱 Detected Android / Termux / AntiGem environment"
    bash "📁 📱 Mobile/install_mobile.sh"
elif [ "$OS_NAME" = "Darwin" ]; then
    echo "🍎 Detected macOS environment"
    bash "📁 🍎 Mac/install_mac.sh"
else
    echo "🐧 Detected Linux environment"
    python3 -m pip install --upgrade pip
    python3 -m pip install -e .
    antiglaude setup-claude || python3 -m gateway.cli setup-claude
    echo "✅ Antiglaude installed! Run: antiglaude start"
fi
