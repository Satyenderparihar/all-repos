@echo off
echo [INFO] Installing FFmpeg-Skill on Windows...
where ffmpeg >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [WARNING] FFmpeg not found. Please install via: winget install Gyan.FFmpeg or choco install ffmpeg
)
where npm >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    npm install
)
echo [SUCCESS] FFmpeg-Skill ready on Windows!
pause
