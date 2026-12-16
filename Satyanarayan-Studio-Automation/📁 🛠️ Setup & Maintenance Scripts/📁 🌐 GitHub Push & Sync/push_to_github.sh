#!/bin/bash
# 1-Click Auto Push Script for Satyanarayan Studio to GitHub
cd "$(dirname "$0")"

echo "Checking git status..."
git status -s

read -p "Enter commit message (Press Enter for default 'Auto update'): " MSG
MSG=${MSG:-"Auto update: $(date '+%Y-%m-%d %H:%M:%S')"}

git add .
git commit -m "$MSG"
git push origin main

echo "✓ All changes successfully pushed to GitHub!"
