"""
backup_manager.py - Automatic and manual DOCX backup management.
Guarantees the original book is NEVER corrupted or overwritten without a safe fallback.
"""

import os
import shutil
import datetime
from pathlib import Path


class BackupManager:
    def __init__(self, docx_path=None):
        self.docx_path = docx_path
        self.backup_dir = None
        if docx_path:
            self.set_docx_path(docx_path)

    def set_docx_path(self, docx_path):
        self.docx_path = os.path.abspath(docx_path)
        base_dir = os.path.dirname(self.docx_path)
        self.backup_dir = os.path.join(base_dir, "backups_genius_editor")
        os.makedirs(self.backup_dir, exist_ok=True)

    def create_backup(self, reason="auto"):
        """Creates a timestamped copy of the current DOCX file.
        Returns the path to the backup file.
        """
        if not self.docx_path or not os.path.exists(self.docx_path):
            raise FileNotFoundError(f"DOCX file not found: {self.docx_path}")

        now = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        stem = Path(self.docx_path).stem
        backup_filename = f"{stem}_backup_{now}_{reason}.docx"
        backup_path = os.path.join(self.backup_dir, backup_filename)

        # Copy with metadata
        shutil.copy2(self.docx_path, backup_path)
        return backup_path

    def list_backups(self):
        """Returns a list of existing backups sorted newest first."""
        if not self.backup_dir or not os.path.exists(self.backup_dir):
            return []

        stem = Path(self.docx_path).stem if self.docx_path else ""
        backups = []
        for f in os.listdir(self.backup_dir):
            if f.endswith(".docx") and stem in f:
                full_path = os.path.join(self.backup_dir, f)
                stat = os.stat(full_path)
                backups.append({
                    "filename": f,
                    "path": full_path,
                    "size_mb": round(stat.st_size / (1024 * 1024), 2),
                    "created": datetime.datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
                })
        backups.sort(key=lambda x: x["created"], reverse=True)
        return backups
