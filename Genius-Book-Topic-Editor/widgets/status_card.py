"""
status_card.py - Right-side panel showing selected topic checklist, book progress, and backup info.
"""

import tkinter as tk
from tkinter import ttk
import theme


class StatusCardWidget(tk.Frame):
    def __init__(self, parent, on_backup_click_cb=None, on_auto_format_all_cb=None, on_batch_infographics_cb=None):
        super().__init__(parent, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        self.on_backup_click_cb = on_backup_click_cb
        self.on_auto_format_all_cb = on_auto_format_all_cb
        self.on_batch_infographics_cb = on_batch_infographics_cb
        self._build_ui()

    def _build_ui(self):
        # 1. Topic Status Card
        lbl_topic_sec = tk.Label(
            self,
            text="📌 TOPIC STATUS",
            font=theme.FONT_SUBTITLE,
            fg=theme.GOLD,
            bg=theme.BG_PANEL
        )
        lbl_topic_sec.pack(anchor="w", padx=12, pady=(12, 6))

        self.box_topic_status = tk.Frame(self, bg=theme.BG_INPUT, bd=1, relief="solid", highlightbackground=theme.BORDER)
        self.box_topic_status.pack(fill="x", padx=12, pady=(0, 10))

        self.lbl_topic_badge = tk.Label(
            self.box_topic_status,
            text="○ PENDING",
            font=theme.FONT_BODY_BOLD,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.RED,
            padx=10,
            pady=4
        )
        self.lbl_topic_badge.pack(fill="x", padx=8, pady=(8, 6))

        # Checklist rows
        chk_frame = tk.Frame(self.box_topic_status, bg=theme.BG_INPUT)
        chk_frame.pack(fill="x", padx=10, pady=(0, 8))

        self.lbl_chk_core = tk.Label(
            chk_frame,
            text="○ Explanation Pending",
            font=theme.FONT_BODY,
            fg=theme.RED,
            bg=theme.BG_INPUT,
            anchor="w"
        )
        self.lbl_chk_core.pack(fill="x", pady=2)

        self.lbl_chk_info = tk.Label(
            chk_frame,
            text="○ Infographic Pending",
            font=theme.FONT_BODY,
            fg=theme.RED,
            bg=theme.BG_INPUT,
            anchor="w"
        )
        self.lbl_chk_info.pack(fill="x", pady=2)

        # Unsaved badge
        self.lbl_sync_status = tk.Label(
            self.box_topic_status,
            text="✓ Synced with DOCX",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_MUTED,
            bg=theme.BG_INPUT
        )
        self.lbl_sync_status.pack(anchor="w", padx=10, pady=(0, 6))

        # 2. Selected Topic Metadata
        lbl_meta_sec = tk.Label(
            self,
            text="📖 TOPIC METADATA",
            font=theme.FONT_SUBTITLE,
            fg=theme.GOLD,
            bg=theme.BG_PANEL
        )
        lbl_meta_sec.pack(anchor="w", padx=12, pady=(6, 4))

        meta_box = tk.Frame(self, bg=theme.BG_INPUT, bd=1, relief="solid", highlightbackground=theme.BORDER)
        meta_box.pack(fill="x", padx=12, pady=(0, 10))

        self.lbl_part = tk.Label(meta_box, text="Part: -", font=theme.FONT_SMALL, fg=theme.TEXT_SECONDARY, bg=theme.BG_INPUT, anchor="w")
        self.lbl_part.pack(fill="x", padx=8, pady=(6, 2))

        self.lbl_chapter = tk.Label(meta_box, text="Chapter: -", font=theme.FONT_SMALL, fg=theme.TEXT_SECONDARY, bg=theme.BG_INPUT, anchor="w")
        self.lbl_chapter.pack(fill="x", padx=8, pady=2)

        self.lbl_hint = tk.Label(meta_box, text="Analogy: -", font=theme.FONT_SMALL, fg=theme.GOLD_LIGHT, bg=theme.BG_INPUT, anchor="w", wraplength=220, justify="left")
        self.lbl_hint.pack(fill="x", padx=8, pady=(2, 6))

        # 3. Overall Book Statistics
        lbl_stat_sec = tk.Label(
            self,
            text="📊 BOOK PROGRESS",
            font=theme.FONT_SUBTITLE,
            fg=theme.GOLD,
            bg=theme.BG_PANEL
        )
        lbl_stat_sec.pack(anchor="w", padx=12, pady=(6, 4))

        stat_box = tk.Frame(self, bg=theme.BG_INPUT, bd=1, relief="solid", highlightbackground=theme.BORDER)
        stat_box.pack(fill="x", padx=12, pady=(0, 10))

        self.lbl_prog_pct = tk.Label(
            stat_box,
            text="0% Complete (0 / 511)",
            font=theme.FONT_BODY_BOLD,
            fg=theme.CYAN,
            bg=theme.BG_INPUT
        )
        self.lbl_prog_pct.pack(fill="x", padx=8, pady=(8, 4))

        self.progress_bar = ttk.Progressbar(stat_box, orient="horizontal", mode="determinate")
        self.progress_bar.pack(fill="x", padx=10, pady=(0, 8))

        self.lbl_stat_details = tk.Label(
            stat_box,
            text="✓ Explanations: 0\n✓ Infographics: 0\n○ Pending Topics: 511",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_SECONDARY,
            bg=theme.BG_INPUT,
            justify="left",
            anchor="w"
        )
        self.lbl_stat_details.pack(fill="x", padx=10, pady=(0, 6))

        btn_auto_format_all = tk.Button(
            stat_box,
            text="⚡ Auto-Format All Explanations",
            font=theme.FONT_SMALL,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.GOLD_LIGHT,
            bd=0,
            padx=8,
            pady=4,
            cursor="hand2",
            command=self._on_auto_format_all_clicked
        )
        btn_auto_format_all.pack(fill="x", padx=10, pady=(0, 4))

        btn_batch_img = tk.Button(
            stat_box,
            text="🖼️ Auto-Attach Infographics",
            font=theme.FONT_SMALL,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.CYAN,
            bd=0,
            padx=8,
            pady=4,
            cursor="hand2",
            command=self._on_batch_infographics_clicked
        )
        btn_batch_img.pack(fill="x", padx=10, pady=(0, 8))

        # 4. Backup Information & Trigger
        lbl_bak_sec = tk.Label(
            self,
            text="🛡 SAFETY BACKUP",
            font=theme.FONT_SUBTITLE,
            fg=theme.GOLD,
            bg=theme.BG_PANEL
        )
        lbl_bak_sec.pack(anchor="w", padx=12, pady=(6, 4))

        bak_box = tk.Frame(self, bg=theme.BG_INPUT, bd=1, relief="solid", highlightbackground=theme.BORDER)
        bak_box.pack(fill="x", padx=12, pady=(0, 10))

        self.lbl_backup_info = tk.Label(
            bak_box,
            text="Automatic backup on each save.\nOriginal document is protected.",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_MUTED,
            bg=theme.BG_INPUT,
            justify="left",
            anchor="w"
        )
        self.lbl_backup_info.pack(fill="x", padx=8, pady=(6, 6))

        btn_manual_backup = tk.Button(
            bak_box,
            text="🛡 Create Backup Now",
            font=theme.FONT_SMALL,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.GOLD_LIGHT,
            bd=0,
            padx=8,
            pady=4,
            cursor="hand2",
            command=self._on_backup_clicked
        )
        btn_manual_backup.pack(fill="x", padx=8, pady=(0, 8))

    def update_topic(self, topic, has_unsaved_changes=False):
        if not topic:
            return

        has_exp = topic["has_explanation"]
        has_img = topic["has_image"]

        # Topic Badge
        if has_exp and has_img:
            self.lbl_topic_badge.config(text="✓ COMPLETE", fg=theme.GREEN)
        elif has_exp or has_img:
            self.lbl_topic_badge.config(text="◑ IN PROGRESS", fg=theme.YELLOW)
        else:
            self.lbl_topic_badge.config(text="○ PENDING", fg=theme.RED)

        # Checklist rows
        if has_exp:
            self.lbl_chk_core.config(text="✓ Explanation Added", fg=theme.GREEN)
        else:
            self.lbl_chk_core.config(text="○ Explanation Pending", fg=theme.RED)

        if has_img:
            self.lbl_chk_info.config(text="✓ Infographic Added", fg=theme.GREEN)
        else:
            self.lbl_chk_info.config(text="○ Infographic Pending", fg=theme.RED)

        # Unsaved
        if has_unsaved_changes:
            self.lbl_sync_status.config(text="● Unsaved Changes (Press Save)", fg=theme.GOLD)
        else:
            self.lbl_sync_status.config(text="✓ Synced with DOCX", fg=theme.TEXT_MUTED)

        # Metadata
        self.lbl_part.config(text=f"Part: {topic.get('part', '-')[:32]}")
        self.lbl_chapter.config(text=f"Chapter: {topic.get('chapter', '-')[:32]}")
        hint = topic.get('hint', '')
        self.lbl_hint.config(text=f"Hint: {hint}" if hint else "Hint: Standard Trading Concept")

    def update_statistics(self, stats):
        total = stats.get("total", 511)
        complete = stats.get("complete", 0)
        with_exp = stats.get("with_explanation", 0)
        with_img = stats.get("with_image", 0)
        pending = stats.get("pending", 0)
        pct = stats.get("pct_complete", 0.0)

        self.lbl_prog_pct.config(text=f"{pct}% Complete ({complete} / {total})")
        self.progress_bar["value"] = pct

        self.lbl_stat_details.config(
            text=f"✓ Explanations: {with_exp} / {total}\n"
                 f"✓ Infographics: {with_img} / {total}\n"
                 f"○ Pending Topics: {pending}"
        )

    def _on_backup_clicked(self):
        if self.on_backup_click_cb:
            self.on_backup_click_cb()

    def _on_auto_format_all_clicked(self):
        if self.on_auto_format_all_cb:
            self.on_auto_format_all_cb()

    def _on_batch_infographics_clicked(self):
        if self.on_batch_infographics_cb:
            self.on_batch_infographics_cb()


