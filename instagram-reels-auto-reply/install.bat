@echo off
echo ========================================================
echo   Instagram Reels Auto-Reply ^& Comment-to-DM Bot
echo ========================================================
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Python is not installed. Please install Python 3.
    pause
    exit /b 1
)

echo [✓] Running setup test...
python instagram_auto_reply.py --info
echo.
echo [✓] Installation complete!
echo To test the simulator:
echo   python instagram_auto_reply.py --test
pause
