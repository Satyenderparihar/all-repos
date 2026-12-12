---
name: Chat Vault Organizer & Archive
description: Rename any AntiGem chat (Antigravity/Claude/OpenCode/Codex), archive or pin chats, organize with folders and tags, search the vault, and export clean Markdown backups.
---

# Satyanarayan Chat Vault

Organize, rename, archive, tag, and export AntiGem chats without modifying the app APK.

## Core Workflow

1. **Discover & Sync Chats**:
   - Optionally call `jarvis_list_chats` first to get current native titles, projects, and agents (`agy`, `claude`, `opencode`, `codex`).
   - Pass those items into `chat_vault_sync_scan` (with `scan_disk: true`) to register all chats safely in `~/chat-vault/vault.json` and `~/chat-vault/INDEX.md`.
2. **Rename Any Chat (`agy` or `claude`)**:
   - Call `chat_vault_save` with `chat_id` and `custom_title`.
   - If the chat's agent is `claude`, you may also call `jarvis_rename_chat` to update Claude Code's native title.
3. **Archive / Pin / Tag Chats**:
   - Call `chat_vault_save` with `status: "archived"` (or `"pinned"` / `"active"`), plus optional `folder`, `tags`, and `note`.
4. **Search & Browse**:
   - Call `chat_vault_list` filtered by `status` (`"active"`, `"archived"`, `"pinned"`, `"all"`), `folder`, `tag`, `agent`, or `query`.
5. **Export Readable Archive**:
   - Call `chat_vault_export_markdown` (`archive_after_export: true` optional) to write a clean Markdown transcript under `~/chat-vault/exports/`.
