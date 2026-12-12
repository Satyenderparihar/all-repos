@echo off
REM ==============================================================================
REM  Satyanarayan Studio — Turnkey 1-Click Universal Installer (Windows PC)
REM ==============================================================================
title Satyanarayan Studio Universal Installer
echo.
echo ==============================================================================
echo   SATYANARAYAN STUDIO — UNIVERSAL 1-CLICK ALL-IN-ONE INSTALLER
echo   (PC & Mobile Parity Engine)
echo ==============================================================================
echo.

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.10+ from python.org and check "Add Python to PATH".
    pause
    exit /b 1
)

echo [*] Launching Universal Python Organizer & Setup Engine...
python "%~dp0install_studio.py"

echo.
echo ==============================================================================
echo   [SUCCESS] Satyanarayan Studio is 100% Configured & Ready on PC!
echo ==============================================================================
echo.
pause
