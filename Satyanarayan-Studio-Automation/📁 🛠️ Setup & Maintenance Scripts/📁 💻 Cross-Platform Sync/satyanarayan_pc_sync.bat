@echo off
title Satyanarayan Studio: PC to Mobile Real-Time Sync
echo ===================================================================
echo 💻 SATYANARAYAN STUDIO: REAL-TIME 2-WAY PC TO MOBILE AUTO-SYNC ENGINE
echo ===================================================================
echo.
echo Starting PC Auto-Sync Daemon in background...
echo Mobile updates will auto-download, and PC updates will auto-push!
echo.
python satyanarayan_pc_sync.py --daemon
pause
