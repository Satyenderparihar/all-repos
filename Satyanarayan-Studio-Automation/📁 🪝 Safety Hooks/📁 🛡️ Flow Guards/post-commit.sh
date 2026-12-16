#!/usr/bin/env bash
# Satyanarayan Studio — Autonomous Post-Commit Auto-Push Hook
# Runs in the background immediately after any local git commit

branch=$(git branch --show-current 2>/dev/null)
if [ -n "$branch" ]; then
    echo "🚀 [Git Autopilot] Auto-pushing branch '$branch' to GitHub..."
    git push origin "$branch" --quiet &
fi
