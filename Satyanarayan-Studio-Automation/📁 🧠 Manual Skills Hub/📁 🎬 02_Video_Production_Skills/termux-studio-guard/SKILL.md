---
name: termux-studio-guard
description: Automated Termux background persistence, system wake-lock management, network disconnect/reconnect auto-resume watchdog, memory/disk cache cleaner, and render supervisor for Satyanarayan Mobile Studio. Use when the user requests "guard", "termux-guard", "wake lock", "background me chalao", "auto resume", "cache clean", "memory free", or "studio guard".
---

# Termux Studio Guard (Background Persistence & Auto-Resume Engine)

`termux-studio-guard` ensures uninterrupted, bulletproof background execution on Android Termux. It prevents Android's aggressive battery optimizations from killing video synthesis, manages wake-locks, monitors network connectivity for seamless auto-resume, and maintains storage hygiene.

---

## 🛡️ Core Guard Architecture

| Module | Purpose | Action |
|---|---|---|
| **Wake-Lock Sentinel** | App-Switching & Screen-Off Protection | Executes `termux-wake-lock` on task start, holds CPU wake state, releases on completion via `termux-wake-unlock`. |
| **Network Watchdog** | Disconnect/Reconnect Resilience | Pings gateway & Google Flow WebSocket; pauses pipeline on drop and seamlessly resumes on reconnect. |
| **Cache & Disk Cleaner** | Storage Optimization | Identifies and flushes temporary intermediate files (`_draft.mp4`, temp stills, unneeded caches) preserving storage. |
| **Process Supervisor** | Crash & Freeze Prevention | Monitors memory pressure (OOM prevention) and throttles heavy OpenCV/FFmpeg loads when necessary. |

---

## 🚀 Guard CLI Commands

The guard script is located at:
`~/.gemini/config/skills/termux-studio-guard/scripts/studio_guard.py`

### 1. Check Studio Health & Status
```bash
python ~/.gemini/config/skills/termux-studio-guard/scripts/studio_guard.py status
```
Outputs:
- Wake-Lock State (`LOCKED` or `UNLOCKED`)
- Internet & Bridge Connectivity (`ONLINE` / `OFFLINE`)
- Available Disk Space in Termux & External Storage
- Active background render jobs

### 2. Lock Wake-State (Uninterrupted Background Work)
```bash
python ~/.gemini/config/skills/termux-studio-guard/scripts/studio_guard.py lock
```

### 3. Unlock Wake-State
```bash
python ~/.gemini/config/skills/termux-studio-guard/scripts/studio_guard.py unlock
```

### 4. Storage & Cache Cleanup
Safely removes orphaned frames and temporary build caches without touching source assets or exported videos:
```bash
python ~/.gemini/config/skills/termux-studio-guard/scripts/studio_guard.py clean
```

### 5. Supervised Command Execution (Auto-Lock + Run + Auto-Unlock)
Wrap any heavy studio command inside the guard:
```bash
python ~/.gemini/config/skills/termux-studio-guard/scripts/studio_guard.py run -- "python studio.py render"
```

---

## 🔄 Network Auto-Resume Protocol

When running network-dependent tasks (Cartesia TTS synthesis, Google Flow asset generation):
1. The guard probes HTTP & WebSocket connectivity every 5 seconds.
2. If network packets drop (`socket.timeout` or `ConnectionRefused`):
   - The ongoing task is safely paused.
   - Guard enters exponential backoff retry (5s, 10s, 20s).
   - Once connection is re-established, the task resumes from the exact line or asset where it stopped (leveraging `VO.tsv` and `flow_manifest.json` idempotency).
3. Zero data loss, zero manual restart needed!
