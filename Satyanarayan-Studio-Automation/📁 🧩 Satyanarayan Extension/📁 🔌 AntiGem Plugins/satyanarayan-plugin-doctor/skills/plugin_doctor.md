---
name: Plugin Doctor Self-Healing
description: Diagnose AntiGem plugin errors from extension-host logs and manifests, fix missing MCP/source links, sync tested drafts to antigem-plugins, and bump versions cleanly.
---

# Plugin Doctor Self-Healing (#81)

Use this workflow whenever a plugin fails to load, has version mismatch, or needs clean release packaging.

## Steps

1. Call `doctor_scan_plugins` (`scope: "all"`) to find manifest issues, unsupported Chrome/Node APIs, missing `.antigem-source.json`, unattached MCP entries, or version mismatches.
2. Call `doctor_check_logs` (`errors_only: true`) to inspect real extension-host runtime failures in `~/extension-host.log`.
3. Fix any code bugs in the draft, reinstall/retest with Developer MCP, then run `doctor_sync_draft_to_repo` to copy clean files into `~/projects/antigem-plugins/<id>/`.
4. Run `doctor_bump_version` (`bump: "patch"` or `"minor"`) so `manifest.json` and `antigem-plugins.json` match before `git push`.
5. Run `doctor_fix_config` if a plugin lacks `.antigem-source.json` or its `mcp_config.json` entry.
