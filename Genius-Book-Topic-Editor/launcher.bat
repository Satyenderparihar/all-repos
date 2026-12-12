@echo off
title GENIUS TRADING WALLAH - BOOK TOPIC CONTENT EDITOR
cd /d "%~dp0"

echo =========================================================================
echo   GENIUS TRADING WALLAH - BOOK TOPIC CONTENT EDITOR (100%% OFFLINE)
echo =========================================================================
echo.

set "PY_BIN="
if exist "C:\Users\satyanarayan verma\AppData\Local\Programs\Python\Python312\python.exe" (
    set "PY_BIN=C:\Users\satyanarayan verma\AppData\Local\Programs\Python\Python312\python.exe"
    set "PYW_BIN=C:\Users\satyanarayan verma\AppData\Local\Programs\Python\Python312\pythonw.exe"
) else (
    where python >nul 2>nul
    if %errorlevel% equ 0 (
        set "PY_BIN=python"
        set "PYW_BIN=pythonw"
    )
)

if "%PY_BIN%"=="" (
    echo [ERROR] Python 3.12 was not found on this system!
    pause
    exit /b 1
)

if exist "%PYW_BIN%" (
    start "" "%PYW_BIN%" app.py
) else (
    start "" %PY_BIN% app.py
)

if %errorlevel% neq 0 (
    "%PY_BIN%" app.py
    pause
)

exit
