#!/bin/bash
set -e
echo "🚀 Setting up Faceless Shorts Automation..."

# Check Node / FFmpeg / Python
if ! command -v ffmpeg &> /dev/null; then
    echo "📦 Installing FFmpeg..."
    if command -v pkg &> /dev/null; then
        pkg install -y ffmpeg nodejs python
    elif command -v brew &> /dev/null; then
        brew install ffmpeg node python
    elif command -v apt &> /dev/null; then
        sudo apt update && sudo apt install -y ffmpeg nodejs npm python3 python3-pip
    fi
fi

if [ -f "scripts/setup.sh" ]; then
    bash scripts/setup.sh
fi

echo "✅ Faceless Shorts environment is ready!"
echo "Check SKILL.md for prompt templates and execution commands."
