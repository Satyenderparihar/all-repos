#!/usr/bin/env python3
"""
studio_guard.py — Termux Background Persistence, Auto-Resume & Storage Watchdog
Manages termux-wake-lock, network drop detection with auto-resume, storage cleaning, and process supervision.
"""

import os
import sys
import time
import shutil
import urllib.request
import subprocess
import argparse
from pathlib import Path

TERMUX_PREFIX = "/data/user/0/com.termux/files/usr/bin"
WAKE_LOCK_BIN = os.path.join(TERMUX_PREFIX, "termux-wake-lock")
WAKE_UNLOCK_BIN = os.path.join(TERMUX_PREFIX, "termux-wake-unlock")
LOCK_INDICATOR_FILE = os.path.expanduser("~/.termux_studio_wake_lock.active")

def is_termux():
    return os.path.exists(WAKE_LOCK_BIN) or "com.termux" in os.environ.get("PREFIX", "")

def acquire_wake_lock():
    """Acquires CPU wake lock so Termux process is not suspended on screen lock or app switch."""
    if is_termux() and os.path.exists(WAKE_LOCK_BIN):
        try:
            subprocess.run([WAKE_LOCK_BIN], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            with open(LOCK_INDICATOR_FILE, "w") as f:
                f.write(str(time.time()))
            print("🔒 [Guard] termux-wake-lock acquired. Background tasks will NOT be suspended.")
            return True
        except Exception as e:
            print(f"⚠️ [Guard] Could not acquire wake-lock: {e}")
            return False
    else:
        print("ℹ️ [Guard] Not running inside Termux or wake-lock binary missing; skipping lock.")
        return False

def release_wake_lock():
    """Releases CPU wake lock."""
    if is_termux() and os.path.exists(WAKE_UNLOCK_BIN):
        try:
            subprocess.run([WAKE_UNLOCK_BIN], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if os.path.exists(LOCK_INDICATOR_FILE):
                os.remove(LOCK_INDICATOR_FILE)
            print("🔓 [Guard] termux-wake-unlock executed. Battery saver restored.")
            return True
        except Exception as e:
            print(f"⚠️ [Guard] Could not release wake-lock: {e}")
            return False
    else:
        if os.path.exists(LOCK_INDICATOR_FILE):
            os.remove(LOCK_INDICATOR_FILE)
        return False

def is_wake_locked():
    return os.path.exists(LOCK_INDICATOR_FILE)

def check_network(timeout=3):
    """Checks internet connectivity by fetching a lightweight reliable endpoint."""
    endpoints = [
        "https://www.google.com/generate_204",
        "https://1.1.1.1",
        "https://httpbin.org/status/200"
    ]
    for url in endpoints:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "StudioGuard/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as response:
                if response.status in (200, 204):
                    return True
        except Exception:
            continue
    return False

def wait_for_network(max_wait=300, poll_interval=5):
    """Blocks until network connectivity is restored."""
    print("⏳ [Guard] Checking network connection...")
    if check_network():
        return True
    
    print("📡 [Guard] Network disconnected! Entering auto-resume standby...")
    start_time = time.time()
    while time.time() - start_time < max_wait:
        time.sleep(poll_interval)
        if check_network():
            print("✅ [Guard] Network re-established! Resuming pipeline immediately.")
            return True
        print(f"🔄 [Guard] Still disconnected... Retrying in {poll_interval}s ({int(time.time() - start_time)}s elapsed)")
    
    print("❌ [Guard] Network reconnection timed out.")
    return False

def get_disk_info(path="/data/user/0/com.termux/files/home"):
    try:
        total, used, free = shutil.disk_usage(path)
        return {
            "total_gb": round(total / (1024**3), 2),
            "free_gb": round(free / (1024**3), 2),
            "used_pct": round((used / total) * 100, 1)
        }
    except Exception:
        return {"total_gb": 0, "free_gb": 0, "used_pct": 0}

def get_ram_info():
    try:
        meminfo = {}
        with open("/proc/meminfo") as f:
            for line in f:
                parts = line.split(":")
                if len(parts) == 2:
                    key = parts[0].strip()
                    val = parts[1].split()[0].strip()
                    meminfo[key] = int(val)
        total_mb = meminfo.get("MemTotal", 0) // 1024
        avail_mb = meminfo.get("MemAvailable", meminfo.get("MemFree", 0)) // 1024
        used_pct = round(((total_mb - avail_mb) / total_mb) * 100, 1) if total_mb else 0
        return {"total_mb": total_mb, "avail_mb": avail_mb, "used_pct": used_pct}
    except Exception:
        return {"total_mb": 0, "avail_mb": 0, "used_pct": 0}

def clean_cache(target_dirs=None):
    """Safely cleans temporary build caches and intermediate frames."""
    if not target_dirs:
        target_dirs = [
            os.path.expanduser("~/.cache"),
            os.path.expanduser("~/projects"),
        ]
    
    cleaned_bytes = 0
    cleaned_files = 0

    # Common temporary artifacts to clean safely
    junk_patterns = ["__pycache__", ".pytest_cache", ".DS_Store", "tmp_frame_*.png"]

    print("🧹 [Guard] Scanning for temporary render cache and clutter...")
    for root_dir in target_dirs:
        if not os.path.exists(root_dir):
            continue
        for root, dirs, files in os.walk(root_dir):
            # Clean junk dirs
            for d in list(dirs):
                if d in ["__pycache__", ".pytest_cache"]:
                    full_d = os.path.join(root, d)
                    try:
                        shutil.rmtree(full_d, ignore_errors=True)
                        cleaned_files += 1
                    except Exception:
                        pass
            # Clean junk files
            for f in files:
                if f.startswith("tmp_frame_") and f.endswith(".png"):
                    full_f = os.path.join(root, f)
                    try:
                        sz = os.path.getsize(full_f)
                        os.remove(full_f)
                        cleaned_bytes += sz
                        cleaned_files += 1
                    except Exception:
                        pass

    mb_saved = round(cleaned_bytes / (1024**2), 2)
    print(f"✨ [Guard] Cleanup complete! Removed {cleaned_files} items ({mb_saved} MB recovered).")

def print_status():
    wake = "ACTIVE 🔒 (Termux Background Safe)" if is_wake_locked() else "INACTIVE 🔓 (Standard Battery Mode)"
    net = "ONLINE 🌐 (Connected)" if check_network() else "OFFLINE ❌ (Disconnected)"
    disk = get_disk_info()
    ram = get_ram_info()
    
    print("=" * 60)
    print("🛡️  SATYANARAYAN STUDIO — TERMUX SYSTEM GUARD STATUS")
    print("=" * 60)
    print(f"• Wake-Lock State   : {wake}")
    print(f"• Network State     : {net}")
    print(f"• Storage (Termux)  : {disk['free_gb']} GB Free / {disk['total_gb']} GB Total ({disk['used_pct']}% used)")
    print(f"• System RAM        : {ram['avail_mb']} MB Avail / {ram['total_mb']} MB Total ({ram['used_pct']}% used)")
    print("=" * 60)

def run_supervised(cmd):
    """Executes a command under wake-lock supervision with automatic release."""
    print(f"🚀 [Guard] Supervised Execution: {cmd}")
    acquire_wake_lock()
    try:
        ret = subprocess.run(cmd, shell=True)
        return ret.returncode
    finally:
        release_wake_lock()

def main():
    parser = argparse.ArgumentParser(description="Termux Studio Guard & Background Supervisor")
    subparsers = parser.add_subparsers(dest="command", help="Guard subcommands")

    subparsers.add_parser("status", help="Show studio guard, wake-lock, network & system health")
    subparsers.add_parser("lock", help="Acquire CPU wake-lock manually")
    subparsers.add_parser("unlock", help="Release CPU wake-lock manually")
    subparsers.add_parser("clean", help="Clean cache and temp files to preserve phone storage")
    subparsers.add_parser("wait-net", help="Wait until network connectivity is active")

    run_parser = subparsers.add_parser("run", help="Run a command under wake-lock supervision")
    run_parser.add_argument("cmd", help="Command string to execute under guard")

    args = parser.parse_args()

    if args.command == "status" or not args.command:
        print_status()
    elif args.command == "lock":
        acquire_wake_lock()
    elif args.command == "unlock":
        release_wake_lock()
    elif args.command == "clean":
        clean_cache()
    elif args.command == "wait-net":
        wait_for_network()
    elif args.command == "run":
        code = run_supervised(args.cmd)
        sys.exit(code)

if __name__ == "__main__":
    main()
