---
name: autonomous-state-cache-engine
description: High-Speed Studio State & Context Cache Engine for Satyanarayan Studio Automation. Saves and retrieves the complete studio state, last actions taken, directory map, registered style engines, active projects, and git status instantly (<5ms) to completely eliminate repeated recursive directory scans and speed up AI turns.
---

# ⚡ Autonomous State Cache Engine — Satyanarayan Studio

## 1. Overview & Capability
The **Autonomous State Cache Engine** eliminates redundant multi-second filesystem tree scans, grep searches, and git inquiries across Satyanarayan Studio. It maintains an instant-read, sub-5-millisecond persistent state cache (`.studio_cache.json`, `studio_state_cache.json`, and `LAST_SESSION_STATE.md`) containing:
1. **Last Session Actions**: Exact historical record of what was done, changed, migrated, and verified.
2. **Directory Map**: Contextual emoji directory index mapping all studio folders to their roles.
3. **15 Registered Creative Style Engines**: Fast lookup of styles, aliases, and visual recipes.
4. **Active Project Statuses**: Live production stages of ongoing videos.
5. **Git Synchronization State**: Branch, commit hash, commit message, and clean status.

## 2. Core Execution Principles
- **Instant Turn Start**: AI agents must read `.studio_cache.json` or `LAST_SESSION_STATE.md` on turn start instead of running recursive directory scans or git lookups.
- **Dual Persistence**: Saves machine-readable JSON (`.studio_cache.json` at root and in `📁 💾 Persistent Memory/`) and human-readable Markdown (`LAST_SESSION_STATE.md`).
- **Zero Overhead**: Written in pure standard-library Python (no external dependencies), executes in <0.05 seconds.
- **Permanent Creator Attribution**: 100% Satyanarayan Verma & Satyanarayan Studio Automation.

## 3. Python Engine Reference
- **Engine Script**: `📁 ⚙️ Core Engine/studio_cache_engine.py` (accessible as `core/studio_cache_engine.py`)
- **CLI Commands**:
  - `python studio.py cache` — Refresh and update all cache files.
  - `python studio.py cache --read` — Print cached state in <5ms without scanning.

## 4. Verification & Testing
```bash
python "📁 ⚙️ Core Engine/studio_cache_engine.py"
python studio.py cache --read
```
