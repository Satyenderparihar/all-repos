@echo off
title GENIUS TRADING WALLAH - BOOK TOPIC CONTENT EDITOR
cd /d "%~dp0"

echo =========================================================================
echo   GENIUS TRADING WALLAH - BOOK TOPIC CONTENT EDITOR (100%% OFFLINE)
echo =========================================================================
echo.

REM 1. Detect Python Executable
set "PY_BIN="

if exist "C:\Users\satyanarayan verma\AppData\Local\Programs\Python\Python312\python.exe" (
    set "PY_BIN=C:\Users\satyanarayan verma\AppData\Local\Programs\Python\Python312\python.exe"
    set "PYW_BIN=C:\Users\satyanarayan verma\AppData\Local\Programs\Python\Python312\pythonw.exe"
) else (
    where python >nul 2>nul
    if %errorlevel% equ 0 (
        set "PY_BIN=python"
        set "PYW_BIN=pythonw"
    ) else (
        where py >nul 2>nul
        if %errorlevel% equ 0 (
            set "PY_BIN=py -3.12"
            set "PYW_BIN=py -3.12"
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

echo Starting Genius Book Topic Editor GUI...
echo Using Python: %PY_BIN%
echo.

REM Try starting with pythonw for clean background GUI
if exist "%PYW_BIN%" (
    start "" "%PYW_BIN%" app.py
) else (
    start "" %PY_BIN% app.py
)

if %errorlevel% neq 0 (
    echo [INFO] Falling back to standard launch...
    "%PY_BIN%" app.py
    pause
)

exit
