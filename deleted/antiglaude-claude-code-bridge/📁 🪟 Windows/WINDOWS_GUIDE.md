# 🪟 Windows 10/11 Setup Guide — Antiglaude Bridge

## Prerequisites
- **Python 3.10+** (checked "Add Python to PATH")
- **Antigravity IDE** logged in with a **burner Google account** (Windows Credential Manager `gemini:antigravity` or `%APPDATA%\Antigravity\User\globalStorage\state.vscdb` is auto-detected)
- **Claude Code CLI** installed

## 1-Click Install
Double-click `install.bat` or run:
```cmd
"📁 🪟 Windows\install_win.bat"
```

## Starting the Gateway
- **Foreground (with logs)**: Run `"📁 🪟 Windows\start_win.bat"`
- **Silent Background**: Double-click `"📁 🪟 Windows\run_bridge_silent.vbs"` (or place a shortcut in `shell:startup`)

## Using with Claude Code in PowerShell
`setup-claude` writes settings to `%USERPROFILE%\.claude\settings.json`. You can also set env vars explicitly in PowerShell:
```powershell
$env:ANTHROPIC_BASE_URL = "http://127.0.0.1:8080"
$env:ANTHROPIC_API_KEY = "test"
$env:CLAUDE_CODE_AUTO_MODE_SERVER = "0"
claude
```
