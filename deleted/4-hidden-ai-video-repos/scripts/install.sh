#!/usr/bin/env bash
# 🚀 1-Click Installer for 4-Hidden-AI-Video-Repos
# Compatible with Android Termux, Linux, and macOS
set -e

echo "=========================================================="
echo "🎬 4 Hidden AI Video Repos — 1-Click Automated Setup"
echo "=========================================================="

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Target Skill Directories
CLAUDE_SKILLS_DIR="$HOME/.claude/skills"
GEMINI_SKILLS_DIR="$HOME/.gemini/config/skills"

mkdir -p "$CLAUDE_SKILLS_DIR"
mkdir -p "$GEMINI_SKILLS_DIR"

echo "Linking skills to Claude Code & Antigravity / Gemini..."

SKILLS=("bang-motion" "vox-explainer" "huashu-art-motion")

for SKILL in "${SKILLS[@]}"; do
    SRC="$SCRIPT_DIR/skills/$SKILL"
    if [ -d "$SRC" ]; then
        # Link for Claude Code
        ln -sf "$SRC" "$CLAUDE_SKILLS_DIR/$SKILL"
        # Link for Gemini / Antigravity
        ln -sf "$SRC" "$GEMINI_SKILLS_DIR/$SKILL"
        echo "  ✅ Linked $SKILL"
    fi
done

echo ""
echo "🎉 Setup Complete! You can now invoke these skills directly:"
echo "   - 'bang-motion': Generate browser-native kinetic typography and charts"
echo "   - 'vox-explainer': Generate Vox-style editorial paper collage explainers"
echo "   - 'huashu-art-motion': Animate traditional paintings and line art via SVG"
echo "=========================================================="
