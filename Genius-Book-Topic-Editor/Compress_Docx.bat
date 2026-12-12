@echo off
title GENIUS TRADING WALLAH - DOCX SMART COMPRESSOR
cd /d "%~dp0"

echo =========================================================================
echo   GENIUS TRADING WALLAH - DOCX SMART COMPRESSOR ^& OPTIMIZER
echo   Reduces 1 GB DOCX down to ~100 MB with 100%% HD Text Quality
echo =========================================================================
echo.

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
    pause
    exit /b 1
)

"%PY_BIN%" compress_docx.py %1

echo.
pause
