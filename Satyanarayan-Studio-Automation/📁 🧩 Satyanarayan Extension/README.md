# 🧩 Satyanarayan Extension — Browser Extension & Extension Skills Hub

> 🔌 **Dedicated Extension Directory**: Keeps the DeepX/Google Flow unpacked extension, all 109 IDE Extension Parity Skills (`ext-*`), and extension archives cleanly separated from Native Studio Skills.

---

## 🗂️ Directory Structure

```text
📁 🧩 Satyanarayan Extension/
├── 📁 🌐 DeepX Browser Extension/    # manifest.json, worker.js, icon.png, plugin.json, antigem-plugins.json
├── 📁 🔌 AntiGem Plugins/            # All custom AntiGem MCP plugins (superfast-studio, plugin-doctor, web-ai-bridge, youtube-autopilot, social-autopilot, chat-vault, starter)
├── 📁 🎯 Extension Skills/           # ALL 109 ext-* IDE extension parity SKILL.md modules (symlinked to ~/.gemini/config/skills/)
└── 📁 📦 Extension Packages/         # Packaged extension archives (youtube-focus-extension.zip, etc.)
```

---

## 📦 Browser Extension Installation (Load Unpacked)

### In Google Chrome / Brave / Edge (PC/Mac):
1. Open `chrome://extensions/` and turn **ON** **Developer mode**.
2. Click **Load unpacked** and select:
   ```text
   Satyanarayan-Studio-Automation/📁 🧩 Satyanarayan Extension/📁 🌐 DeepX Browser Extension/
   ```

### In Kiwi Browser (Android Phone):
1. Open Kiwi Browser ➔ **Extensions** ➔ Enable **Developer mode**.
2. Tap **Load unpacked** and select `📁 🧩 Satyanarayan Extension/📁 🌐 DeepX Browser Extension/`.

---

## 🎯 Extension Skills Parity (109 Extensions)
- All `ext-*` skills live cleanly inside `📁 🎯 Extension Skills/` (never cluttering `📁 🎯 Native Skills/`) and are automatically symlinked into `~/.gemini/config/skills/` by `python studio.py organize`.
- Regenerate or sync extension skills anytime via:
  ```bash
  python "📁 ⚙️ Core Engine/📁 📱 Mobile & Autonomous/generate_all_extension_skills.py"
  python studio.py organize
  ```
