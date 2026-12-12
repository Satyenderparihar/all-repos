@echo off
REM 🚀 1-Click Windows Installer for 4-Hidden-AI-Video-Repos
echo ==========================================================
echo 🎬 4 Hidden AI Video Repos - Windows Automated Setup
echo ==========================================================

set SCRIPT_DIR=%~dp0..
set CLAUDE_SKILLS_DIR=%USERPROFILE%\.claude\skills
set GEMINI_SKILLS_DIR=%USERPROFILE%\.gemini\config\skills

if not exist "%CLAUDE_SKILLS_DIR%" mkdir "%CLAUDE_SKILLS_DIR%"
if not exist "%GEMINI_SKILLS_DIR%" mkdir "%GEMINI_SKILLS_DIR%"

echo Copying skills to Claude Code and AI Agent directories...

xcopy /E /I /Y "%SCRIPT_DIR%\skills\bang-motion" "%CLAUDE_SKILLS_DIR%\bang-motion"
xcopy /E /I /Y "%SCRIPT_DIR%\skills\vox-explainer" "%CLAUDE_SKILLS_DIR%\vox-explainer"
xcopy /E /I /Y "%SCRIPT_DIR%\skills\huashu-art-motion" "%CLAUDE_SKILLS_DIR%\huashu-art-motion"

xcopy /E /I /Y "%SCRIPT_DIR%\skills\bang-motion" "%GEMINI_SKILLS_DIR%\bang-motion"
xcopy /E /I /Y "%SCRIPT_DIR%\skills\vox-explainer" "%GEMINI_SKILLS_DIR%\vox-explainer"
xcopy /E /I /Y "%SCRIPT_DIR%\skills\huashu-art-motion" "%GEMINI_SKILLS_DIR%\huashu-art-motion"

echo.
echo Setup Complete! Skills are ready to use in Claude Code & Antigravity.
echo ==========================================================
pause
