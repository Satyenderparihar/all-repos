#!/usr/bin/env bash
# Reference Video Style Matcher - 1-Click Reproducible Setup
# Compatible with: Android Termux, Linux (Ubuntu/Debian/Arch), and macOS

set -euo pipefail

echo "=========================================================="
echo "🎬 Installing Reference Video Style Matcher..."
echo "=========================================================="

# 1. Check Python
if ! command -v python3 &>/dev/null; then
    echo "❌ python3 not found. Installing..."
    if command -v pkg &>/dev/null; then
        pkg install -y python
    elif command -v apt-get &>/dev/null; then
        sudo apt-get update && sudo apt-get install -y python3 python3-pip
    elif command -v brew &>/dev/null; then
        brew install python
    fi
fi

# 2. Check FFmpeg
if ! command -v ffmpeg &>/dev/null || ! command -v ffprobe &>/dev/null; then
    echo "⚠️ ffmpeg/ffprobe not found. Installing..."
    if command -v pkg &>/dev/null; then
        pkg install -y ffmpeg
    elif command -v apt-get &>/dev/null; then
        sudo apt-get update && sudo apt-get install -y ffmpeg
    elif command -v brew &>/dev/null; then
        brew install ffmpeg
    fi
fi

# 3. Python dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt --quiet || pip3 install -r requirements.txt --quiet

# 4. Global Agent Skills Auto-Link
echo "🔗 Registering Agent Skills (Antigravity, Claude Code, Codex, OpenCode)..."
SKILL_DIRS=(
    "$HOME/.gemini/config/skills"
    "$HOME/.agents/skills"
    "$HOME/.claude/skills"
    "$HOME/.config/opencode/skills"
)

for target_dir in "${SKILL_DIRS[@]}"; do
    if [ -d "$(dirname "$target_dir")" ]; then
        mkdir -p "$target_dir"
        cp -r skills/reference-style-matcher "$target_dir/" 2>/dev/null || true
        cp -r skills/ved-ai-style "$target_dir/" 2>/dev/null || true
        echo "  ✓ Installed skills in $target_dir"
    fi
done

chmod +x scripts/*.py

echo "=========================================================="
echo "✅ Setup Complete! Ready for 1-Click Autonomous Video Editing."
echo "Usage Examples:"
echo "  1. Analyze reference video:"
echo "     python scripts/analyze_reference.py <video.mp4> --out analysis/"
echo "  2. Compile new Style Skill:"
echo "     python scripts/build_style_skill.py --telemetry analysis/style_telemetry.json --name <slug> --out skills/"
echo "  3. Auto-edit raw video in saved style:"
echo "     python scripts/auto_video_editor.py --raw raw.mp4 --style skills/ved-ai-style/style_profile.json --out output.mp4"
echo "=========================================================="
