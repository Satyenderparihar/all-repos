#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$SCRIPT_DIR"

if [ -d ".venv" ]; then
    source .venv/bin/activate
fi

echo "🚀 Starting Antiglaude Bridge Gateway on http://127.0.0.1:8080 ..."
python3 -m gateway.cli start
