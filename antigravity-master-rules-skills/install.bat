@echo off
REM ==============================================================================
REM 🚀 1-Click Restore & Installation Engine for Windows PC
REM Satyanarayan Rules, Skills & Configs Restore Engine
REM ==============================================================================

set SCRIPT_DIR=%~dp0
set TARGET_CONFIG=%USERPROFILE%\.gemini\config
set TARGET_RULES=%TARGET_CONFIG%\rules
set TARGET_PLUGINS=%TARGET_CONFIG%\plugins
set TARGET_SKILLS=%TARGET_CONFIG%\skills

echo ===================================================
echo [!] RESTORING MASTER RULES, CONFIGS ^& SKILLS FOR PC
echo ===================================================

if not exist "%TARGET_RULES%" mkdir "%TARGET_RULES%"
if not exist "%TARGET_PLUGINS%" mkdir "%TARGET_PLUGINS%"
if not exist "%TARGET_SKILLS%" mkdir "%TARGET_SKILLS%"
if not exist "D:\Antigravity - Agent" mkdir "D:\Antigravity - Agent"
if not exist "D:\Antigem" mkdir "D:\Antigem"

for %%F in (AGENTS.md CLAUDE.md GEMINI.md gravitas-invariants.md) do (
    if exist "%SCRIPT_DIR%rules\%%F" copy /Y "%SCRIPT_DIR%rules\%%F" "%TARGET_RULES%\"
)
if exist "%SCRIPT_DIR%rules\USER_GLOBAL_GEMINI.md" copy /Y "%SCRIPT_DIR%rules\USER_GLOBAL_GEMINI.md" "%USERPROFILE%\.gemini\GEMINI.md"
copy /Y "%SCRIPT_DIR%configs\mcp_config.json" "%TARGET_CONFIG%\"
copy /Y "%SCRIPT_DIR%configs\config.json" "%TARGET_CONFIG%\"
if exist "%SCRIPT_DIR%configs\superfast_cache.json" copy /Y "%SCRIPT_DIR%configs\superfast_cache.json" "%TARGET_CONFIG%\"

xcopy /E /I /Y "%SCRIPT_DIR%plugins\*" "%TARGET_PLUGINS%\"
xcopy /E /I /Y "%SCRIPT_DIR%skills\standalone\*" "%TARGET_SKILLS%\"

echo [*] Checking GitHub CLI (gh) and Python...
where gh >nul 2>&1
if %errorlevel% neq 0 (
    if exist "C:\Program Files\GitHub CLI\gh.exe" (
        set "PATH=%PATH%;C:\Program Files\GitHub CLI"
    ) else (
        echo [*] Installing GitHub CLI automatically via winget...
        winget install --id GitHub.cli -e --accept-source-agreements --accept-package-agreements
        if exist "C:\Program Files\GitHub CLI\gh.exe" set "PATH=%PATH%;C:\Program Files\GitHub CLI"
    )
)

where python >nul 2>&1
if %errorlevel% neq 0 (
    if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" (
        set "PATH=%PATH%;%LOCALAPPDATA%\Programs\Python\Python312;%LOCALAPPDATA%\Programs\Python\Python312\Scripts"
    ) else (
        echo [*] Installing Python 3.12 automatically via winget...
        winget install --id Python.Python.3.12 -e --accept-source-agreements --accept-package-agreements
        if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" set "PATH=%PATH%;%LOCALAPPDATA%\Programs\Python\Python312;%LOCALAPPDATA%\Programs\Python\Python312\Scripts"
    )
)

where gh >nul 2>&1
if %errorlevel%==0 (
    gh auth status >nul 2>&1
    if %errorlevel% neq 0 (
        echo [*] Opening 1-click browser login for GitHub...
        gh auth login -p https -w
    )
)

if not exist "D:\Antigravity - Agent\Satyanarayan-Studio-Automation" (
    where gh >nul 2>&1
    if %errorlevel%==0 (
        echo [*] Cloning Satyanarayan-Studio-Automation into D:\Antigravity - Agent\...
        gh repo clone Satyenderparihar/Satyanarayan-Studio-Automation "D:\Antigravity - Agent\Satyanarayan-Studio-Automation"
    )
)

where python >nul 2>&1
if %errorlevel%==0 (
    echo [*] Linking skills into %TARGET_SKILLS%...
    python -c "import os, json, subprocess; script_dir=os.environ.get('SCRIPT_DIR','.').rstrip('\\'); target_skills=os.path.expanduser(r'~/.gemini/config/skills'); studio_base=r'D:\Antigravity - Agent'; mp=os.path.join(script_dir,'skills','skills_symlink_manifest.json'); m=json.load(open(mp,encoding='utf-8')) if os.path.exists(mp) else {}; [((lambda rel,tgt: [(lambda c: (subprocess.run(['cmd','/c','mklink','/J',os.path.join(target_skills,k),c],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) if (c and not os.path.exists(os.path.join(target_skills,k))) else None))(next((p for p in ([os.path.join(studio_base, rel[11:].replace('/','\\'))] if rel.startswith('~/projects/') else []) + ([os.path.join(studio_base, tgt.split('/projects/',1)[1].replace('/','\\'))] if tgt and '/projects/' in tgt else []) if os.path.exists(p)), None))])(v.get('relative_target',''), v.get('target',''))) for k,v in m.items() if v.get('type')=='symlink']; print('[OK] Windows skill junctions check complete!')"
)

echo ===================================================
echo [OK] ALL RULES, AUTOMATION AND SKILLS RESTORED!
echo      Antigravity: D:\Antigravity - Agent\
echo      AntiGem:     D:\Antigem\
echo ===================================================
pause
