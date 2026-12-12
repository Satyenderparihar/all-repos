#!/usr/bin/env bash
# 1-Click Universal Installer for Linux, macOS & Android (Termux)
set -e

echo "🚀 Installing Image-to-JSON Prompt & Multi-Angle Ad Generator..."

if command -v python3 &>/dev/null; then
    PYTHON_CMD="python3"
elif command -v python &>/dev/null; then
    PYTHON_CMD="python"
else
    echo "❌ Python is required but not installed."
    exit 1
fi

echo "📦 Installing Python dependencies via pip..."
$PYTHON_CMD -m pip install -r requirements.txt --quiet || pip install -r requirements.txt

if [ ! -f "config.json" ]; then
    cp config.example.json config.json
    echo "⚙️ Created config.json from template."
fi

mkdir -p outputs

echo "✅ Installation complete!"
echo "👉 Quickstart: python3 scripts/engine.py "Luxury Matte Black Headphones""
