@echo off
setlocal enabledelayedexpansion
set "SKILLS_DIR=%USERPROFILE%\.gemini\config\skills"
if not exist "%SKILLS_DIR%" mkdir "%SKILLS_DIR%"

echo Installing AI Video Skills (Remotion) into %SKILLS_DIR%...
for /d %%D in ("%~dp0skills\*") do (
    set "NAME=%%~nxD"
    if exist "%SKILLS_DIR%\!NAME!" rmdir /s /q "%SKILLS_DIR%\!NAME!"
    xcopy /e /i /y "%%D" "%SKILLS_DIR%\!NAME!" >nul
    echo   + Installed !NAME!
)
echo Done! All AI Video Skills are ready for AntiGem.
pause
