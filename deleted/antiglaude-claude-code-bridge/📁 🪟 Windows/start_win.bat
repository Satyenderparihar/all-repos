@echo off
cd /d "%~dp0\.."
if exist ".venv\Scripts\activate.bat" (
    call .venv\Scripts\activate.bat
)
echo 🚀 Starting Antiglaude Bridge on http://127.0.0.1:8080 ...
python -m gateway.cli start
pause
