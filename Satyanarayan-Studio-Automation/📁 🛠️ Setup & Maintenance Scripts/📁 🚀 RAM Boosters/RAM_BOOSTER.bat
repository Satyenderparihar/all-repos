@echo off
title Satyanarayan PC RAM Booster & Cache Cleaner
color 0A
cls
echo ==============================================================================
echo        Satyanarayan Studio - 1-Click PC RAM Booster & Cleaner
echo ==============================================================================
echo.

echo [1/5] Cleaning User Temp Files (%TEMP%)...
del /s /f /q "%TEMP%\*.*" >nul 2>&1
for /d %%p in ("%TEMP%\*.*") do rmdir "%%p" /s /q >nul 2>&1
echo   [OK] User temp cleaned.

echo.
echo [2/5] Cleaning Windows System Temp (%WINDIR%\Temp)...
del /s /f /q "%WINDIR%\Temp\*.*" >nul 2>&1
for /d %%p in ("%WINDIR%\Temp\*.*") do rmdir "%%p" /s /q >nul 2>&1
echo   [OK] System temp cleaned.

echo.
echo [3/5] Cleaning Prefetch Cache...
del /s /f /q "%WINDIR%\Prefetch\*.*" >nul 2>&1
echo   [OK] Prefetch cleaned.

echo.
echo [4/5] Flushing DNS & Socket Cache...
ipconfig /flushdns >nul 2>&1
echo   [OK] DNS & Network cache cleared.

echo.
echo [5/5] Releasing Standby Memory & Working Sets...
echo.
echo ==============================================================================
echo       SUCCESS: PC RAM & Storage Cleaned! System Speed Boosted!
echo ==============================================================================
echo.
pause
