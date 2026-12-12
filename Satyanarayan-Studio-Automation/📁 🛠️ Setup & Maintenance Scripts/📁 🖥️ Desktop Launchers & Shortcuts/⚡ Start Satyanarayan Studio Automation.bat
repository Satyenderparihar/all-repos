@echo off
chcp 65001 >nul
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
title 🎬 Satyanarayan Studio Automation — Master Production Engine
cd /d "%~dp0"

echo ======================================================================
echo   🎬 SATYANARAYAN STUDIO AUTOMATION — MASTER PRODUCTION ENGINE (PC & MOBILE)
echo ======================================================================
echo   • Location: %~dp0
echo   • 14 Creative Styles: Vox, Stickman, Noir, Heist, Geopolitical, Arcade, etc.
echo   • 152 Pro Manual Skills: Thumbnails, Video, Audio DSP, YouTube Growth
echo   • Cartesia Voice Sync: Satyanarayan Verma (Sample-0 Dead-Air Trimming)
echo ======================================================================
echo.
echo   [1] 🚀 Run Turnkey Mobile Production Pipeline (mobile_run.py)
echo   [2] 🎬 Studio v2 Full Workflow (studio.py)
echo   [3] 🎨 List all 14 Creative Styles & Recipes
echo   [4] 🔍 Run Engine Self-Test (selftest)
echo   [5] 🔄 Sync / Pull Latest Updates from GitHub
echo   [6] 💻 Open Command Prompt in Studio Directory
echo.
set /p opt="Select an option (1-6) [default: 1]: "
if "%opt%"=="" set opt=1

if "%opt%"=="1" (
    echo.
    python mobile_run.py
    pause
    goto :eof
)
if "%opt%"=="2" (
    echo.
    echo Available studio commands:
    echo   python studio.py new ^<project_path^>
    echo   python studio.py voice
    echo   python studio.py plan
    echo   python studio.py prompts
    echo   python studio.py render
    echo.
    cmd /k
    goto :eof
)
if "%opt%"=="3" (
    echo.
    python studio.py styles
    echo.
    pause
    goto :eof
)
if "%opt%"=="4" (
    echo.
    python studio.py selftest
    echo.
    pause
    goto :eof
)
if "%opt%"=="5" (
    echo.
    echo Pulling latest updates from GitHub...
    git pull origin main
    echo.
    pause
    goto :eof
)
if "%opt%"=="6" (
    cmd /k
    goto :eof
)

pause
