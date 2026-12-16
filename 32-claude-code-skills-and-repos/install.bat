@echo off
echo ⚡ Installing Claude Code Skills ^& Toolkit...
where node >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Node.js is required. Please install Node.js v20+.
    exit /b 1
)
echo Installing skills CLI...
call npm install -g skills
echo Setup complete! Run: python scripts/quick_install.py
