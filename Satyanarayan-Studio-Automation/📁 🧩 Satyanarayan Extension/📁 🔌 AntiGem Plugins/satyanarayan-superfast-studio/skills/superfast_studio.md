---
name: Superfast Studio Control
description: Use Satyanarayan Superfast Studio MCP tools for 1-call workspace pulse, project read/write/export, $0 WebView automation, skill/rule lookup, and live GitHub parity verification.
---

# Superfast Studio Control

Use these tools instead of slow directory scans (`ls -R`, `find`) whenever checking studio status, editing project files, automating web pages, or exporting videos.

## Workflow

1. **Workspace & Status**: Call `studio_pulse` at session start, and `studio_project_status` to check any video project's pipeline stage.
2. **Project Read/Write/Export**: Use `studio_project_read` to inspect `LINES.tsv`, `SHOTS.json`, or `EDIT.json`; `studio_project_write` to validate and save them directly; and `studio_export_sdcard` to mirror finished files into `/storage/emulated/0/Satyanarayan_Studio/<project>/`.
3. **$0 WebView Automation**: Use `web_extract_page` to pull clean script/media data from any open website (or pass `url`), and `web_automate_action` (`inspect_controls`, `tap`, `type`, `upload`) for trusted Android touches and silent file uploads.
4. **Skills, Rules, Parity & Media**: Use `studio_skill_lookup`, `studio_rule_read`, `studio_github_parity`, `studio_media_inspect`, and `studio_memory`.
