@echo off
title GENIUS TRADING WALLAH - 1-CLICK GITHUB BACKUP & SYNC
cd /d "%~dp0"

echo =========================================================================
echo   GENIUS TRADING WALLAH - 1-CLICK GITHUB BACKUP & SYNC (PRIVATE CLOUD)
echo =========================================================================
echo.

echo [INFO] Checking Git status...
git status -s

echo.
echo [INFO] Staging any new changes...
git add .

for /f "tokens=*" %%i in ('git status --porcelain') do set HAS_CHANGES=1

if defined HAS_CHANGES (
    echo [INFO] Committing new updates...
    git commit -m "auto-backup: book and editor update (%date% %time%)"
) else (
    echo [INFO] No new local edits detected. Checking for unpushed commits...
)

echo.
echo [INFO] Pushing changes to Private GitHub Repository...
echo URL: https://github.com/Satyenderparihar/Genius-Book-Topic-Editor
echo.

git push origin main

if %ERRORLEVEL% equ 0 (
    echo.
    echo =========================================================================
    echo   SUCCESS! Aapka poora data GitHub Private Cloud par safely save ho gaya!
    echo =========================================================================
) else (
    echo.
    echo [ERROR] Push failed! Please check your internet connection and try again.
)

echo.
pause
