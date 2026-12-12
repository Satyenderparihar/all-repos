@echo off
chcp 65001 >nul
title 🚄 Satyanarayan Studio — Superfast Bullet Train Automation
cd /d "%~dp0"

echo =================================================================
echo   🚄 SATYANARAYAN STUDIO — SUPERFAST BULLET TRAIN ENGINE ACTIVATED
echo =================================================================
echo.
echo [1/3] Running Morning Health & Diagnostic Pulse...
python studio.py daily
echo.
echo [2/3] Checking Work & Context Memory...
python studio.py memory
echo.
echo [3/3] Scanning Global Intelligence Radar...
python studio.py radar
echo.
echo =================================================================
echo   Ready for Action! Launching Studio Shell...
echo   Commands:
echo     python studio.py bullet [project]   - Run Turbo Video Production
echo     python studio.py doctor [error]     - Auto-Heal & Synthesize Skill
echo     python studio.py styles             - View 14 Creative Styles
echo =================================================================
cmd /k
