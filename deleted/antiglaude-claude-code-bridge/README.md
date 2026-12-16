# ⚡ Antiglaude — Claude Code ↔ Google Antigravity Local Bridge (Multi-OS Edition)

[![License](https://img.shields.io/badge/license-MIT-111111.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg)](https://fastapi.tiangolo.com)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Compatible-orange.svg)](https://code.claude.com)
[![RAM Safe](https://img.shields.io/badge/RAM%20Usage-~60--120MB-brightgreen.svg)](#hardware--ram-safety)

> Multi-OS standalone package of [`sksarvesh007/antiglaude`](https://github.com/sksarvesh007/antiglaude) (featured in [`@baqar.dev`](https://www.instagram.com/baqar.dev/) Reel) — a high-performance local Anthropic Messages & OpenAI Chat Completions gateway bridge connecting **Claude Code CLI** with **Google Antigravity & Gemini** models (`claude-sonnet-4-6`, `claude-opus-4-6-thinking`, `gemini-3-flash`, `gemini-2.5-pro`).

> [!WARNING]
> **Use at your own risk (Burner Account Only!)**: Google actively detects, suspends, and bans accounts using unofficial protocol proxies and automated gateways. **NEVER connect your primary personal or workplace Google account.** Always use a dedicated burner Google account.

---

## 🏗️ Architecture

```
+----------------------------------+     +----------------------------------+
|         Claude Code CLI          |     |      OpenAI Compatible SDKs      |
|    Anthropic Messages Protocol   |     |    LangChain, Cursor, Continue   |
+-----------------+----------------+     +-----------------+----------------+
                  |                                        |
                  | POST /v1/messages                      | POST /v1/chat/completions
                  +-------------------+--------------------+
                                      |
                                      v
+---------------------------------------------------------------------------+
|                   Antiglaude Local Bridge (127.0.0.1:8080)                |
|  • Anthropic SSE & Safeguards Parser   • OpenAI /v1/chat/completions      |
|  • OpenAPI-to-Protobuf Schema Sanitizer (strips propertyNames, anyOf)     |
|  • Auto OAuth Token Refresher & TUI Quota Monitor (~1,500 reqs/day)       |
+-------------------------------------+-------------------------------------+
                                      |
                                      v
+---------------------------------------------------------------------------+
|                  Google Cloud Code / Antigravity Inference                |
+---------------------------------------------------------------------------+
```

---

## 📂 Multi-OS Repository Structure

| Directory | Platform | Contents |
|---|---|---|
| `📁 🍎 Mac/` | **macOS (Intel & Apple Silicon)** | `install_mac.sh`, `start_mac.sh`, `MAC_GUIDE.md` (`launchd` daemon support) |
| `📁 🪟 Windows/` | **Windows 10 / 11** | `install_win.bat`, `start_win.bat`, `run_bridge_silent.vbs`, `WINDOWS_GUIDE.md` |
| `📁 📱 Mobile/` | **Android (Termux / AntiGem)** | `install_mobile.sh`, `start_mobile.sh`, `MOBILE_TERMUX_GUIDE.md` |
| `📁 📖 Guides & Notes/` | **All Platforms** | Reel breakdown (`@baqar.dev`), Master CLI & API Guide, Security & Ban Warning |
| `gateway/` & `antigravity_observer/` | **Core Python Engine** | Complete upstream FastAPI proxy, TUI control panel & observability server |

---

## 🛡️ Hardware & RAM Safety
- **Disk Size**: ~266 KB source + ~45 MB Python dependencies (`fastapi`, `uvicorn`, `httpx`, `pydantic`, `rich`, `typer`)
- **Active RAM**: **~60–120 MB** (No local LLM weights downloaded — 100% safe for Android Termux & low-RAM PCs)

---

## ⚡ 1-Click Quick Start

### 🍎 macOS / 🐧 Linux / 📱 Android Termux
```bash
git clone https://github.com/Satyenderparihar/antiglaude-claude-code-bridge.git
cd antiglaude-claude-code-bridge
bash install.sh
```

### 🪟 Windows 10/11
```cmd
git clone https://github.com/Satyenderparihar/antiglaude-claude-code-bridge.git
cd antiglaude-claude-code-bridge
install.bat
```

### Start & Connect Claude Code
```bash
antiglaude start          # Terminal 1: Start local proxy on http://127.0.0.1:8080
antiglaude tui            # Optional: Open live TUI quota & latency dashboard
antiglaude setup-claude   # Write ~/.claude/settings.json with /model picker
claude                    # Launch Claude Code CLI
```

---

## 🙏 Credits & License
- **Upstream Author**: [`sksarvesh007/antiglaude`](https://github.com/sksarvesh007/antiglaude) (MIT License)
- **Featured By**: `@baqar.dev` (Sayed Baqar Abbas)
