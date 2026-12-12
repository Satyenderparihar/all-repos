@echo off
echo [INFO] Installing Faceless Shorts Automation on Windows...
where ffmpeg >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [WARNING] FFmpeg not found. Please install via: winget install Gyan.FFmpeg
)
where python >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    pip install -r requirements.txt 2>nul
)
echo [SUCCESS] Ready to create faceless shorts!
pause
