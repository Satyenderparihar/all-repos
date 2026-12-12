# 🛠️ Satyanarayan Studio // Setup & Maintenance Scripts

> ⚡ **Turnkey Automation & Sync Utilities**: Scripts for 1-click installation, dependency management, PC-to-Mobile cross-syncing, and Git automation across Windows, macOS, Linux, and Android Termux.

---

## 🚀 1-Click Installers

| Script | Platform | Description |
| :--- | :--- | :--- |
| **[`ONE_CLICK_STUDIO_SETUP.bat`](ONE_CLICK_STUDIO_SETUP.bat)** | Windows PC | Double-click to automatically configure Python, FFmpeg, fonts, skills, and studio environment in under 10 seconds. |
| **[`ONE_CLICK_STUDIO_SETUP.sh`](ONE_CLICK_STUDIO_SETUP.sh)** | Android Termux / Mac / Linux | 1-line shell script to bootstrap Python packages, media libraries, and system paths. |
| **[`setup_mobile.sh`](setup_mobile.sh)** | Android (Termux) | Tailored Termux package manager setup (`pkg install ffmpeg python-pillow`) with memory safety limits. |
| **[`master_setup.sh`](master_setup.sh)** | Universal Unix | Full studio setup verifying audio drivers, fonts, and CLI shortcuts. |

---

## 🔄 PC & Mobile Synchronization

| Script | Purpose |
| :--- | :--- |
| **[`satyanarayan_pc_sync.py`](satyanarayan_pc_sync.py)** | Cross-platform Python sync engine that bi-directionally synchronizes projects, assets, and rules between phone and desktop. |
| **[`satyanarayan_pc_sync.bat`](satyanarayan_pc_sync.bat)** | Windows batch wrapper for 1-click execution. |
| **[`satyanarayan_pc_sync.sh`](satyanarayan_pc_sync.sh)** | Unix shell wrapper for terminal and Termux runs. |
| **[`bidirectional_cross_sync.py`](bidirectional_cross_sync.py)** | Advanced file diff and delta sync utility ensuring 100% hash parity. |

---

## 🧰 Maintenance & Git Utilities

| Script | Purpose |
| :--- | :--- |
| **[`auto_git_push.py`](auto_git_push.py)** | Safe auto-staging and committing utility that guards against committing secrets or API keys. |
| **[`push_to_github.sh`](push_to_github.sh)** | Shell helper for streamlined GitHub synchronization. |
| **[`create_shortcut.py`](create_shortcut.py)** | Creates an icon shortcut on Desktop for instant studio launch. |
| **[`chat_duration_tracker.py`](chat_duration_tracker.py)** | Tracks production turnaround times from script creation to final master render. |

---

## 💡 Quick Usage Example

### On Android Phone (Termux):
```bash
bash "📁 🛠️ Setup & Maintenance Scripts/setup_mobile.sh"
```

### On Windows PC:
Simply double-click `ONE_CLICK_STUDIO_SETUP.bat`!

### On macOS / Linux:
```bash
bash "📁 🛠️ Setup & Maintenance Scripts/ONE_CLICK_STUDIO_SETUP.sh"
```

