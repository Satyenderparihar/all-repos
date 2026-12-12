# 🍎 macOS Setup Guide — Antiglaude Bridge

## Prerequisites
- macOS with **Python 3.10+** (or `uv` installed: `brew install uv`)
- **Antigravity IDE** logged in with a **dedicated burner Google account** (never primary/workplace)
- **Claude Code CLI** installed (`npm install -g @anthropic-ai/claude-code` or native installer)

## 1-Click Install
```bash
bash "📁 🍎 Mac/install_mac.sh"
```

## Background Service (`launchd`)
Antiglaude includes a native macOS LaunchAgent (`~/Library/LaunchAgents/com.antiglaude.bridge.plist`):
```bash
make daemon-install    # Auto-start on login with KeepAlive
make daemon-status     # Check service & logs (~/.antiglaude/bridge.stdout.log)
make daemon-uninstall  # Stop & remove LaunchAgent
```

## Daily Usage
```bash
make tui               # Open Terminal Control Panel (quota meter, model switcher)
claude                 # Launch Claude Code (uses /model picker via ~/.claude/settings.json)
```
