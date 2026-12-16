#!/bin/bash
set -e
echo "🚀 Installing FFmpeg-Skill across platforms..."

# Check FFmpeg
if ! command -v ffmpeg &> /dev/null; then
    echo "📦 FFmpeg not found, installing..."
    if command -v pkg &> /dev/null; then
        pkg install -y ffmpeg nodejs
    elif command -v brew &> /dev/null; then
        brew install ffmpeg node
    elif command -v apt &> /dev/null; then
        sudo apt update && sudo apt install -y ffmpeg nodejs npm
    elif command -v choco &> /dev/null; then
        choco install ffmpeg nodejs
    fi
fi

if command -v npm &> /dev/null; then
    echo "📦 Installing npm dependencies / linking globally..."
    npm install
fi

echo "✅ FFmpeg-Skill installed successfully!"
echo "Run 'npx ffmpeg-skill' or check SKILL.md for agent instructions."
