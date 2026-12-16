#!/usr/bin/env bash
# Satyanarayan Studio — Autonomous Pre-Commit Workspace Organizer Hook
# Verifies workspace organization before every commit and auto-organizes if drift is detected.

set -e
REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
ORG_SCRIPT="$REPO_ROOT/📁 ⚙️ Core Engine/📁 🔄 Sync & Workspace/satyanarayan_workspace_organizer.py"

if [ -f "$ORG_SCRIPT" ]; then
    if ! python3 "$ORG_SCRIPT" --check --quiet; then
        echo "🧹 [Git Autopilot] Re-organizing workspace layout before commit..."
        python3 "$ORG_SCRIPT" --quiet
        echo "⚠️ [Git Autopilot] Files were auto-organized. Review 'git status' and re-stage before committing."
        exit 1
    fi
fi
