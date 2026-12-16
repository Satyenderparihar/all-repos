@echo off
REM 1-Click Universal Installer for Windows
echo 🚀 Installing Image-to-JSON Prompt ^& Multi-Angle Ad Generator...

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed or not in PATH. Please install Python 3.9+.
    pause
    exit /b 1
)

echo 📦 Installing dependencies from requirements.txt...
python -m pip install -r requirements.txt

if not exist config.json (
    copy config.example.json config.json
    echo ⚙️ Created config.json from template.
)

if not exist outputs mkdir outputs

echo.
echo ✅ Installation complete!
echo 👉 Quickstart: python scripts\engine.py "Luxury Matte Black Headphones"
pause
