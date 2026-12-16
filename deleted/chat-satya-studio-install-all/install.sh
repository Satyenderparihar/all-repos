#!/usr/bin/env bash
set -e
TARGET="$HOME/.gemini/config/skills"
mkdir -p "$TARGET"
cp -r skills/* "$TARGET/"
echo "[OK] Installed bundled skills to $TARGET"
