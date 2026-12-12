@echo off
echo ==========================================================
echo 🪟 Installing Antiglaude Bridge on Windows 10/11
echo ==========================================================

python -m venv .venv
if errorlevel 1 (
    echo [ERROR] Python 3.10+ not found. Please install Python and add to PATH.
    pause
    exit /b 1
)

call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -e .
python -m gateway.cli setup-claude

echo.
echo ==========================================================
echo ✅ Windows Setup Complete!
echo 👉 Start Gateway: "📁 🪟 Windows\start_win.bat"
echo 👉 Silent Background Run: wscript "📁 🪟 Windows\run_bridge_silent.vbs"
echo ⚠️  WARNING: Always use a dedicated burner Google account!
echo ==========================================================
pause
