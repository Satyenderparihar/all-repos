@echo off
chcp 65001 >nul
title Genius Book - Auto MD and Infographics Sync Agent
color 0A
cls

echo =====================================================================
echo       GENIUS BOOK - 1-CLICK AUTO MD AND INFOGRAPHICS AGENT
echo =====================================================================
echo.
echo [1/5] Fetching and syncing latest updates from GitHub...
git -C "D:\Antigravity - Agent\Genius_Book_Topic_Editor" pull --rebase origin main >nul 2>&1

echo [2/5] Scanning for Markdown (.md) and HD Infographics (.png)...
echo [3/5] Transforming MDs into Ultra-Premium Textbook Standard...
echo [4/5] Attaching 100% Original HD Infographics (Zero Quality Loss)...
echo [5/5] Committing and Pushing to GitHub (origin main)...
echo.

set "PYTHON_EXE=C:\Users\satyanarayan verma\AppData\Local\Programs\Python\Python312\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"

"%PYTHON_EXE%" "D:\Antigravity - Agent\Genius_Book_Topic_Editor\auto_md_to_github_agent.py" --force

echo.
echo =====================================================================
echo  Ultra-Premium Book and Infographics Sync Complete! (Press any key)
echo =====================================================================
pause >nul
