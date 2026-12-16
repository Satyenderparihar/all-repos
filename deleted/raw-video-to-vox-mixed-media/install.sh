#!/bin/bash
set -e
echo "🚀 Setting up Raw Video to Vox Mixed-Media Workflow..."

if ! command -v python3 &> /dev/null; then
    if command -v pkg &> /dev/null; then
        pkg install -y python ffmpeg
    elif command -v brew &> /dev/null; then
        brew install python ffmpeg
    elif command -v apt &> /dev/null; then
        sudo apt update && sudo apt install -y python3 python3-pip ffmpeg
    fi
fi

if [ -f "requirements.txt" ]; then
    pip3 install -r requirements.txt || pip install -r requirements.txt
fi

echo "✅ Environment configured successfully!"
echo "Run 'python3 scripts/generate_prompt.py' to generate custom prompts."
