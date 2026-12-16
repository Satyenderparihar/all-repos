#!/usr/bin/env bash
set -euo pipefail

echo "=========================================================="
echo "🍎 Installing Antiglaude Bridge on macOS"
echo "=========================================================="

if command -v uv >/dev/null 2>&1; then
    echo "⚡ Installing with uv..."
    uv sync
    uv run antiglaude setup-claude
else
    echo "🐍 Installing with pip3..."
    python3 -m venv .venv
    source .venv/bin/activate
    pip install --upgrade pip
    pip install -e .
    antiglaude setup-claude
fi

echo ""
echo "✅ macOS setup complete!"
echo "👉 Start Gateway: bash "📁 🍎 Mac/start_mac.sh""
echo "👉 Install Auto-Start Daemon: antiglaude daemon install"
echo "⚠️  WARNING: Always use a dedicated burner Google account, NEVER your primary account."
