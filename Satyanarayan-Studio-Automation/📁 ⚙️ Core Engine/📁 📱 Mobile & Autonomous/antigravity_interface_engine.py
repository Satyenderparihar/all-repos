#!/usr/bin/env python3
"""
Antigravity Unified 3-Panel Interface Engine
============================================
Autonomous layout architect for Satyanarayan Mobile Studio.
Enforces 100% exact Antigravity IDE UI architecture:
- Left Column:   Project Files / Explorer
- Center Column: Active Conversation / Chat in Editor
- Right Column:  Claude Agents / AI Inspectors (Secondary Sidebar / Auxiliary Bar)
"""

import os
import sys
import glob
import json
import sqlite3
import subprocess

USER_HOME = os.path.expanduser("~")

CONFIG_TARGETS = [
    os.path.join(USER_HOME, "Library/Application Support/Code/User"),
    os.path.join(USER_HOME, "Library/Application Support/Antigravity IDE/User"),
    os.path.join(USER_HOME, "Library/Application Support/Antigravity/User"),
]

WORKSPACE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WORKSPACE_SETTINGS_PATH = os.path.join(WORKSPACE_DIR, ".vscode/settings.json")

ANTIGRAVITY_SETTINGS = {
    "workbench.sideBar.location": "left",
    "workbench.layoutControl.enabled": True,
    "workbench.layoutControl.type": "both",
    "workbench.editor.showTabs": "multiple",
    "workbench.activityBar.location": "default",
    "workbench.panel.defaultLocation": "bottom",
    "workbench.tree.indent": 16,
    "workbench.tree.renderIndentGuides": "always",
    "chat.editor.fontFamily": "default",
    "chat.viewSessions.orientation": "stacked",
    "chat.commandCenter.enabled": True,
}

ANTIGRAVITY_KEYBINDINGS = [
    {
        "key": "cmd+alt+c",
        "command": "workbench.action.chat.openInEditor"
    },
    {
        "key": "cmd+alt+r",
        "command": "workbench.action.reloadWindow"
    }
]

CLAUDE_PANEL_ID = "workbench.view.extension.claude-dev-ActivityBar"
ANTIGRAVITY_PANEL_ID = "antigravity.agentViewContainerId"


def patch_json_file(file_path, patch_dict):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    current_data = {}
    if os.path.exists(file_path):
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                current_data = json.load(f)
        except Exception:
            current_data = {}
    current_data.update(patch_dict)
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(current_data, f, indent=4)
    print(f"  [OK] Patched settings: {file_path}")


def patch_keybindings(file_path):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    existing_keys = []
    if os.path.exists(file_path):
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                existing_keys = json.load(f)
        except Exception:
            existing_keys = []
    
    existing_commands = {k.get("command") for k in existing_keys if isinstance(k, dict)}
    updated = False
    for kb in ANTIGRAVITY_KEYBINDINGS:
        if kb["command"] not in existing_commands:
            existing_keys.append(kb)
            updated = True
    
    if updated or not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(existing_keys, f, indent=4)
        print(f"  [OK] Keybindings configured: {file_path}")


def patch_sqlite_global_db(db_path):
    if not os.path.exists(db_path):
        return
    try:
        conn = sqlite3.connect(db_path)
        c = conn.cursor()

        # 1. Auxiliary Bar pinned panels (Right Side)
        c.execute('SELECT value FROM ItemTable WHERE key = "workbench.auxiliarybar.pinnedPanels"')
        row = c.fetchone()
        pinned = json.loads(row[0]) if row else []
        if not any(p.get("id") == CLAUDE_PANEL_ID for p in pinned):
            pinned.append({
                "id": CLAUDE_PANEL_ID,
                "pinned": True,
                "visible": True,
                "order": len(pinned) + 1
            })
            c.execute('INSERT OR REPLACE INTO ItemTable (key, value) VALUES (?, ?)',
                      ("workbench.auxiliarybar.pinnedPanels", json.dumps(pinned)))
            print(f"  [OK] Added Claude to Right Auxiliary Bar in: {db_path}")

        # 2. Remove Claude from Left Activity Bar so it stays strictly on the right
        c.execute('SELECT value FROM ItemTable WHERE key = "workbench.activity.pinnedViewlets2"')
        row = c.fetchone()
        if row:
            act = json.loads(row[0])
            new_act = [item for item in act if item.get("id") != CLAUDE_PANEL_ID]
            if len(new_act) != len(act):
                c.execute('UPDATE ItemTable SET value = ? WHERE key = "workbench.activity.pinnedViewlets2"',
                          (json.dumps(new_act),))
                print(f"  [OK] Removed Claude from Left Activity Bar in: {db_path}")

        # 3. Add placeholder in Auxiliary Bar
        c.execute('SELECT value FROM ItemTable WHERE key = "workbench.auxiliarybar.placeholderPanels"')
        row = c.fetchone()
        placeholders = json.loads(row[0]) if row else []
        if not any(p.get("id") == CLAUDE_PANEL_ID for p in placeholders):
            placeholders.append({
                "id": CLAUDE_PANEL_ID,
                "name": "Claude Dev",
                "themeIcon": {"id": "robot"},
                "isBuiltin": False,
                "views": []
            })
            c.execute('INSERT OR REPLACE INTO ItemTable (key, value) VALUES (?, ?)',
                      ("workbench.auxiliarybar.placeholderPanels", json.dumps(placeholders)))

        conn.commit()
        conn.close()
    except Exception as e:
        print(f"  [WARN] Global SQLite update notice: {e}")


def patch_sqlite_workspace_db(db_path):
    if not os.path.exists(db_path):
        return
    try:
        conn = sqlite3.connect(db_path)
        c = conn.cursor()

        # Update viewContainersWorkspaceState
        c.execute('SELECT value FROM ItemTable WHERE key = "workbench.auxiliarybar.viewContainersWorkspaceState"')
        row = c.fetchone()
        if row:
            vcs = json.loads(row[0])
            if not any(v.get("id") == CLAUDE_PANEL_ID for v in vcs):
                vcs.append({"id": CLAUDE_PANEL_ID, "visible": True})
                c.execute('UPDATE ItemTable SET value = ? WHERE key = "workbench.auxiliarybar.viewContainersWorkspaceState"',
                          (json.dumps(vcs),))

        # Enforce panels visibility
        c.execute('INSERT OR REPLACE INTO ItemTable (key, value) VALUES ("workbench.auxiliaryBar.hidden", "false")')
        c.execute('INSERT OR REPLACE INTO ItemTable (key, value) VALUES ("workbench.sideBar.hidden", "false")')
        c.execute('INSERT OR REPLACE INTO ItemTable (key, value) VALUES ("workbench.auxiliaryBar.size", "350")')
        c.execute('INSERT OR REPLACE INTO ItemTable (key, value) VALUES ("workbench.sideBar.size", "260")')

        conn.commit()
        conn.close()
    except Exception as e:
        pass


def execute_layout_unification():
    print("=" * 60)
    print("🚀 ACTIVATING ANTIGRAVITY 3-PANEL INTERFACE ENGINE")
    print("=" * 60)

    # 1. Apply Settings & Keybindings across all IDE environments
    for target_dir in CONFIG_TARGETS:
        if os.path.exists(os.path.dirname(target_dir)):
            settings_file = os.path.join(target_dir, "settings.json")
            keybindings_file = os.path.join(target_dir, "keybindings.json")
            patch_json_file(settings_file, ANTIGRAVITY_SETTINGS)
            patch_keybindings(keybindings_file)

            # Global state DB
            global_db = os.path.join(target_dir, "globalStorage/state.vscdb")
            patch_sqlite_global_db(global_db)

            # Workspace state DBs
            ws_dbs = glob.glob(os.path.join(target_dir, "workspaceStorage/*/state.vscdb"))
            for ws_db in ws_dbs:
                patch_sqlite_workspace_db(ws_db)

    # 2. Apply Workspace Settings
    patch_json_file(WORKSPACE_SETTINGS_PATH, ANTIGRAVITY_SETTINGS)

    print("\n✅ Antigravity 3-Panel Unified Layout Successfully Enforced!")
    print("   [1] Left Panel:      Explorer & File Tree (Width: ~260px)")
    print("   [2] Center Panel:    Active Conversation / Chat in Editor (Cmd+Alt+C)")
    print("   [3] Right Panel:     Claude Agents / AI Overview (Width: ~350px)")
    print("   [4] Quick Reload:    Press Cmd+Alt+R or Cmd+Shift+P -> Reload Window")
    print("=" * 60)


if __name__ == "__main__":
    execute_layout_unification()

