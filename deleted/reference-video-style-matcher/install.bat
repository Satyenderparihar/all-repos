@echo off
REM Reference Video Style Matcher - 1-Click Windows 11 Setup

echo ==========================================================
echo 🎬 Installing Reference Video Style Matcher for Windows...
echo ==========================================================

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed or not in PATH! Please install Python 3.10+.
    pause
    exit /b 1
)

ffmpeg -version >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️ FFmpeg is not in PATH! Please ensure ffmpeg and ffprobe are installed.
)

echo 📦 Installing Python dependencies...
python -m pip install -r requirements.txt --quiet

echo 🔗 Copying skills to global Agent Skills directories...
set "GEMINI_SKILLS=%USERPROFILE%\.gemini\config\skills"
set "CLAUDE_SKILLS=%USERPROFILE%\.claude\skills"
set "AGENTS_SKILLS=%USERPROFILE%\.agents\skills"

if exist "%USERPROFILE%\.gemini\config" (
    mkdir "%GEMINI_SKILLS%" 2>nul
    xcopy /E /I /Y "skills\reference-style-matcher" "%GEMINI_SKILLS%\reference-style-matcher" >nul
    xcopy /E /I /Y "skills\ved-ai-style" "%GEMINI_SKILLS%\ved-ai-style" >nul
    echo   ✓ Installed skills in %GEMINI_SKILLS%
)

if exist "%USERPROFILE%\.claude" (
    mkdir "%CLAUDE_SKILLS%" 2>nul
    xcopy /E /I /Y "skills\reference-style-matcher" "%CLAUDE_SKILLS%\reference-style-matcher" >nul
    xcopy /E /I /Y "skills\ved-ai-style" "%CLAUDE_SKILLS%\ved-ai-style" >nul
    echo   ✓ Installed skills in %CLAUDE_SKILLS%
)

echo ==========================================================
echo ✅ Setup Complete!
echo ==========================================================
pause
