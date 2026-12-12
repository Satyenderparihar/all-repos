#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""autonomous_youtube_autopilot_daemon.py:
Permanent Autonomous YouTube Skills & Engine Daemon for Satyanarayan Studio.

Guarantees 100% Zero-Manual Operation:
- Silently runs in the background with SIGHUP & App-Swipe immunity.
- Periodically scans GitHub for trending YouTube automation, video tools, hooks & CTR skills.
- Autonomously ingests, compiles executable engines, activates runtime, and pushes to GitHub.
- User NEVER has to run a single CLI command manually.
"""

import os
import sys
import time
import json
import signal
import datetime
import traceback
import subprocess

STUDIO_ROOT = "/data/user/0/com.termux/files/home/projects/satyanarayan_mobile_studio/satyanarayan_mobile_studio"
LOG_DIR = os.path.expanduser("~/.gemini/logs")
LOG_FILE = os.path.join(LOG_DIR, "youtube_autopilot_daemon.log")
HEARTBEAT_FILE = os.path.join(LOG_DIR, "youtube_autopilot_heartbeat.json")
HARVESTER_SCRIPT = os.path.join(STUDIO_ROOT, "youtube_universal_skills_engine.py")

INTERVAL_SECONDS = 4 * 3600  # Scan every 4 hours

def log(msg: str):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{now}] [Autopilot Daemon] {msg}"
    print(line, flush=True)
    try:
        os.makedirs(LOG_DIR, exist_ok=True)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass

def update_heartbeat(status: str, extra: dict = None):
    try:
        os.makedirs(LOG_DIR, exist_ok=True)
        data = {
            "timestamp": datetime.datetime.now().isoformat(),
            "status": status,
            "pid": os.getpid(),
            "extra": extra or {}
        }
        with open(HEARTBEAT_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    except Exception:
        pass

def acquire_wake_lock():
    try:
        subprocess.run(["termux-wake-lock"], capture_output=True, timeout=5)
    except Exception:
        pass

def run_harvest_cycle():
    log("🛰️ Starting autonomous YouTube skills scan on GitHub...")
    update_heartbeat("scanning")
    try:
        res = subprocess.run(
            [sys.executable, HARVESTER_SCRIPT, "--auto", "--limit", "5"],
            cwd=STUDIO_ROOT,
            capture_output=True,
            text=True,
            timeout=600
        )
        if res.returncode == 0:
            log("✅ Harvest cycle completed successfully & pushed to GitHub!")
            update_heartbeat("idle", {"last_run": "success", "summary": res.stdout[-400:] if res.stdout else "ok"})
        else:
            log(f"⚠️ Harvest cycle exited with code {res.returncode}: {res.stderr[-300:] if res.stderr else 'unknown'}")
            update_heartbeat("idle", {"last_run": "warning", "code": res.returncode})
    except subprocess.TimeoutExpired:
        log("⏱️ Harvest cycle timed out after 10m. Rescheduling for next cycle.")
        update_heartbeat("idle", {"last_run": "timeout"})
    except Exception as e:
        log(f"❌ Error during harvest cycle: {e}")
        update_heartbeat("error", {"error": str(e)})

def daemon_loop():
    acquire_wake_lock()
    log("🚀 Autonomous YouTube Skills Daemon started. SIGHUP immunity active.")
    update_heartbeat("running")

    # Run initial cycle immediately
    run_harvest_cycle()

    while True:
        try:
            log(f"💤 Sleeping for {INTERVAL_SECONDS // 3600} hours until next scan...")
            update_heartbeat("sleeping", {"next_scan_seconds": INTERVAL_SECONDS})
            
            # Sleep in 60s increments to allow graceful wake/shutdown
            for _ in range(INTERVAL_SECONDS // 60):
                time.sleep(60)
                acquire_wake_lock()
                
            run_harvest_cycle()
        except Exception as e:
            log(f"⚠️ Exception in daemon loop: {e}. Retrying in 120s...")
            time.sleep(120)

def main():
    # Ignore SIGHUP for true detachment
    signal.signal(signal.SIGHUP, signal.SIG_IGN)
    daemon_loop()

if __name__ == "__main__":
    main()
