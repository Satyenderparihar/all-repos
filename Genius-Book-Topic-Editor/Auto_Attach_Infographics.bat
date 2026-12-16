@echo off
title GENIUS TRADING WALLAH - AUTO ATTACH INFOGRAPHICS
cd /d "%~dp0"

echo =========================================================================
echo   GENIUS TRADING WALLAH - AUTO INFOGRAPHIC MATCHER ^& INSERTER
echo =========================================================================
echo.

REM 1. Detect Python Executable
set "PY_BIN="

if exist "C:\Users\satyanarayan verma\AppData\Local\Programs\Python\Python312\python.exe" (
    set "PY_BIN=C:\Users\satyanarayan verma\AppData\Local\Programs\Python\Python312\python.exe"
) else (
    where python >nul 2>nul
    if %errorlevel% equ 0 (
        set "PY_BIN=python"
    ) else (
        where py >nul 2>nul
        if %errorlevel% equ 0 (
            set "PY_BIN=py -3.12"
        )
    )
)

if "%PY_BIN%"=="" (
    echo [ERROR] Python 3.12 was not found on this system!
    echo Please install Python 3.12 or check PATH.
    echo.
    pause
    exit /b 1
)

echo Using Python: %PY_BIN%
echo Scanning and running auto attach infographics...
echo.

"%PY_BIN%" auto_attach_infographics.py

echo.
pause
