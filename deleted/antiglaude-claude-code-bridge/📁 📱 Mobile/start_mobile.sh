#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$SCRIPT_DIR"

if [ -f ".env" ]; then
    set -a
    source ".env"
    set +a
fi

if [ -z "${GOOGLE_REFRESH_TOKEN:-}" ]; then
    echo "⚠️  GOOGLE_REFRESH_TOKEN is not set."
    echo "   Export GOOGLE_REFRESH_TOKEN (from a burner account) or copy state.vscdb if testing locally."
fi

echo "📱 Starting Antiglaude Bridge on http://127.0.0.1:8080 ..."
python3 -m gateway.cli start
