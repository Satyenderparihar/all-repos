#!/usr/bin/env bash
set -e
echo "⚡ Installing Claude Code Skills & Toolkit..."

# Check node
if command -v node >/dev/null 2>&1; then
    echo "✓ Node.js detected: $(node -v)"
else
    echo "❌ Node.js is required. Please install Node.js v20+."
    exit 1
fi

# Install Skills CLI if needed
if ! command -v skills >/dev/null 2>&1; then
    echo "Installing @agentic/skills CLI..."
    npm install -g skills || true
fi

echo "✓ Setup complete! Run: python scripts/quick_install.py"
