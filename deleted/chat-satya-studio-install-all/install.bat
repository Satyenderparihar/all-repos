@echo off
set TARGET=%USERPROFILE%\.gemini\config\skills
if not exist "%TARGET%" mkdir "%TARGET%"
xcopy /E /I /Y skills\* "%TARGET%\" >nul
echo [OK] Installed bundled skills to %TARGET%
