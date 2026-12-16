# 🪝 Satyanarayan Studio // Safety & Flow Guard Hooks

> 🛡️ **Autonomous Rate-Limiting & Anti-Ban Protection**: Hooks that intercept and rate-guard Google Flow prompt dispatches to eliminate `PUBLIC_ERROR_UNUSUAL_ACTIVITY` errors.

---

## 🗂️ Hook Components

- **`flow_guard_hook.py`**: Intercepts MCP and CLI calls to Google Flow; enforces a device-wide shared ledger (`~/.satyanarayan_flow_guard.json`) with an exact 0.5s–1.3s delay between prompts.
- **`install_guard.py` / `install_guard.sh`**: Installs the safety hook into Claude Code and Antigravity configuration paths.

