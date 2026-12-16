---
name: ext-mutantdino-resourcemonitor
description: Displays current CPU stats, memory/disk consumption, and battery percentage remaining.
version: 1.0.7
type: extension_parity_skill
author: mutantdino
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Resource Monitor — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: System Resource & Memory Gauge  
> 📦 **Extension ID**: `mutantdino.resourcemonitor` (v1.0.7)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `mutantdino.resourcemonitor` |
| **Display Name** | `Resource Monitor` |
| **Publisher** | `mutantdino` |
| **Version** | `v1.0.7` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob monitor` |

---

## 📖 What This Extension Does
Displays current CPU stats, memory/disk consumption, and battery percentage remaining.

### 🌟 Key Highlights & Capabilities
- `resmon.showcpuusage`: Show CPU Usage. In Windows, this percentage is calculated with processor time, which doesn't quite match the task manager figure.
- `resmon.showcpufreq`: Show CPU Frequency.
- `resmon.showmem`: Show consumed and total memory as a fraction.
- `resmon.showbattery`: Show battery percentage remaining.
- `resmon.updatefrequencyms`: How frequently to query systeminformation. The minimum is 200 ms as to prevent accidentally updating so fast as to freeze up your machine.
- `resmon.frequnit`: Unit used for the CPU frequency (GHz-Hz).

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
_Runs automatically as an inline background service with zero manual commands needed._

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `resmon.show.cpuusage` | `boolean` | Toggles the display of CPU Usage |
| `resmon.show.cpufreq` | `boolean` | Toggles the display of CPU frequency |
| `resmon.show.mem` | `boolean` | Toggles the display of memory consumption |
| `resmon.show.battery` | `boolean` | Toggles the display of battery percentage remaining if a device w |
| `resmon.show.disk` | `boolean` | Toggles the display of disk space information |
| `resmon.show.cputemp` | `boolean` | Toggles the display of CPU temperature |

*(Supports 11 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob monitor
```

### 💡 Mobile Execution Details
- **Headless Action**: Monitors free RAM, disk storage, and CPU load to ensure Termux remains safe from out-of-memory kills.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob monitor
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered automatically before heavy operations like video keying or audio mixing.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
