#!/usr/bin/env bash
set -e

SKILLS_DIR="$HOME/.gemini/config/skills"
mkdir -p "$SKILLS_DIR"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Installing AI Video Skills (Remotion) into $SKILLS_DIR..."
for skill in "$SCRIPT_DIR/skills/"*; do
  if [ -d "$skill" ]; then
    name="$(basename "$skill")"
    rm -rf "$SKILLS_DIR/$name"
    cp -r "$skill" "$SKILLS_DIR/$name"
    echo "  + Installed $name"
  fi
done
echo "Done! All AI Video Skills are ready for AntiGem."
