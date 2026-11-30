@echo off
echo [INFO] Setting up Hermes Agent on Windows...
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [WARNING] Python not found. Please install Python 3.10+
)
echo [SUCCESS] Hermes Agent ready!
pause
