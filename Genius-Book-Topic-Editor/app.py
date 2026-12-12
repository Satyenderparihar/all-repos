"""
app.py - Main Desktop Application Window for Genius Trading Wallah - Book Topic Content Editor.
100% Free, 100% Offline.
"""

import os
import sys
import threading
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

import theme
from book_engine import BookEngine
from exporters import BookExporter
from widgets.topic_selector import TopicSelectorWidget
from widgets.concept_editor import ConceptEditorWidget
from widgets.infographic_viewer import InfographicViewerWidget
from widgets.status_card import StatusCardWidget


DEFAULT_BOOK_CANDIDATES = [
    r"D:\Antigravity - Agent\Genius_Book_Topic_Editor\Forex_Compressed_HD.docx",
    r"C:\Users\satyanarayan verma\Downloads\Forex_Compressed_HD.docx",
    r"C:\Users\satyanarayan verma\Downloads\Forex.docx",
    r"D:\Antigravity - Agent\Genius_Book_Topic_Editor\Forex_Trading_Encyclopedia_Master_Clean_0.docx",
    r"C:\Users\satyanarayan verma\Downloads\Forex_Trading_Encyclopedia_Master_Clean_0.docx",
    r"C:\Users\satyanarayan verma\Forex_Trading_Master_Book.docx"
]


class GeniusBookEditorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GENIUS TRADING WALLAH — BOOK TOPIC CONTENT EDITOR (100% OFFLINE)")
        self.root.geometry("1400x880")
        self.root.minsize(1100, 700)
        self.root.configure(bg=theme.BG_DARK)

        theme.apply_theme(self.root)

        self.engine = BookEngine()
        self.exporter = BookExporter(self.engine)
        self.current_topic_id = None
        self.has_unsaved_changes = False

        self._build_ui()
        self._bind_shortcuts()

        # Auto-load book if found
        self.root.after(100, self._auto_load_default_book)

    def _build_ui(self):
        # 1. Top Navigation & Book Selector Bar
        self._build_top_bar()

        # 2. Main Paned Layout (Left: Topics Tree, Center: Editor & Infographic, Right: Status & Stats)
        self.main_paned = tk.PanedWindow(
            self.root,
            orient="horizontal",
            bg=theme.BORDER,
            bd=0,
            sashwidth=4,
            sashrelief="flat"
        )
        self.main_paned.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        # Left Column: Searchable Topic Selector
        self.topic_selector = TopicSelectorWidget(self.main_paned, on_topic_select_cb=self._on_topic_selected)
        self.main_paned.add(self.topic_selector, minsize=320, width=340)

        # Center Column: Selected Topic Info, Core Concept Editor, Infographic Box
        self.center_frame = tk.Frame(self.main_paned, bg=theme.BG_DARK)
        self._build_center_column(self.center_frame)
        self.main_paned.add(self.center_frame, minsize=520, width=640)

        # Right Column: Status Card, Progress, Backups
        self.status_card = StatusCardWidget(
            self.main_paned,
            on_backup_click_cb=self.create_manual_backup,
            on_auto_format_all_cb=self.auto_format_all_explanations_dialog,
            on_batch_infographics_cb=self.batch_import_infographics_dialog
        )
        self.main_paned.add(self.status_card, minsize=260, width=300)

        # 3. Bottom Action Bar
        self._build_bottom_bar()

    def _build_top_bar(self):
        top_frame = tk.Frame(self.root, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        top_frame.pack(fill="x", padx=8, pady=8)

        # Left Title / Brand
        brand_frame = tk.Frame(top_frame, bg=theme.BG_PANEL)
        brand_frame.pack(side="left", padx=12, pady=8)

        lbl_brand = tk.Label(
            brand_frame,
            text="GENIUS TRADING WALLAH",
            font=theme.FONT_TITLE,
            fg=theme.GOLD,
            bg=theme.BG_PANEL
        )
        lbl_brand.pack(anchor="w")

        lbl_sub = tk.Label(
            brand_frame,
            text="The Complete Guide to Forex Trading — Zero to Master Trading Blueprint — 2026",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_SECONDARY,
            bg=theme.BG_PANEL
        )
        lbl_sub.pack(anchor="w")

        # Right File Operations
        file_frame = tk.Frame(top_frame, bg=theme.BG_PANEL)
        file_frame.pack(side="right", padx=12, pady=8)

        self.lbl_file_status = tk.Label(
            file_frame,
            text="No Book Loaded",
            font=theme.FONT_SMALL,
            fg=theme.YELLOW,
            bg=theme.BG_PANEL,
            wraplength=350,
            justify="right"
        )
        self.lbl_file_status.pack(side="left", padx=10)

        btn_open = tk.Button(
            file_frame,
            text="📂 Open Book DOCX",
            font=theme.FONT_BODY_BOLD,
            bg=theme.GOLD,
            fg=theme.BG_DARK,
            bd=0,
            padx=10,
            pady=4,
            cursor="hand2",
            command=self.open_book_dialog
        )
        btn_open.pack(side="left", padx=4)

        btn_reload = tk.Button(
            file_frame,
            text="🔄 Reload",
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.TEXT_PRIMARY,
            bd=0,
            padx=8,
            pady=4,
            cursor="hand2",
            command=self.reload_book
        )
        btn_reload.pack(side="left", padx=4)

        btn_auto_format = tk.Button(
            file_frame,
            text="⚡ Auto-Format All Explanations",
            font=theme.FONT_BODY_BOLD,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.GOLD_LIGHT,
            bd=0,
            padx=10,
            pady=4,
            cursor="hand2",
            command=self.auto_format_all_explanations_dialog
        )
        btn_auto_format.pack(side="left", padx=4)

        btn_batch_img = tk.Button(
            file_frame,
            text="🖼️ Batch Auto-Attach Infographics",
            font=theme.FONT_BODY_BOLD,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.CYAN,
            bd=0,
            padx=10,
            pady=4,
            cursor="hand2",
            command=self.batch_import_infographics_dialog
        )
        btn_batch_img.pack(side="left", padx=4)

        btn_compress = tk.Button(
            file_frame,
            text="🗜️ Compress Book DOCX",
            font=theme.FONT_BODY_BOLD,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.GOLD_LIGHT,
            bd=0,
            padx=10,
            pady=4,
            cursor="hand2",
            command=self.compress_docx_dialog
        )
        btn_compress.pack(side="left", padx=4)

    def _build_center_column(self, parent):
        # 1. Selected Topic Banner
        self.banner_frame = tk.Frame(parent, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        self.banner_frame.pack(fill="x", pady=(0, 6))

        self.lbl_sel_topic = tk.Label(
            self.banner_frame,
            text="SELECT A TOPIC FROM THE LIST TO BEGIN",
            font=theme.FONT_TITLE,
            fg=theme.GOLD_LIGHT,
            bg=theme.BG_PANEL,
            anchor="w"
        )
        self.lbl_sel_topic.pack(fill="x", padx=14, pady=(10, 2))

        self.lbl_sel_hint = tk.Label(
            self.banner_frame,
            text="Content entered below is inserted directly into this topic's existing book areas.",
            font=theme.FONT_BODY,
            fg=theme.TEXT_SECONDARY,
            bg=theme.BG_PANEL,
            anchor="w"
        )
        self.lbl_sel_hint.pack(fill="x", padx=14, pady=(0, 10))

        # 2. Vertical Split: Core Concept Editor (top) & Infographic Box (bottom)
        self.center_split = tk.PanedWindow(
            parent,
            orient="vertical",
            bg=theme.BORDER,
            bd=0,
            sashwidth=4,
            sashrelief="flat"
        )
        self.center_split.pack(fill="both", expand=True)

        self.concept_editor = ConceptEditorWidget(self.center_split, on_change_cb=self._on_content_changed)
        self.center_split.add(self.concept_editor, minsize=250, height=360)

        self.infographic_viewer = InfographicViewerWidget(self.center_split, on_image_change_cb=self._on_content_changed)
        self.center_split.add(self.infographic_viewer, minsize=200, height=260)

    def _build_bottom_bar(self):
        bottom_frame = tk.Frame(self.root, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        bottom_frame.pack(fill="x", padx=8, pady=(0, 8))

        # Left: Save & Navigation
        left_box = tk.Frame(bottom_frame, bg=theme.BG_PANEL)
        left_box.pack(side="left", padx=10, pady=8)

        self.btn_save = tk.Button(
            left_box,
            text="💾 SAVE TOPIC (Ctrl+S)",
            font=theme.FONT_BODY_BOLD,
            bg=theme.GREEN,
            fg=theme.BG_DARK,
            bd=0,
            padx=14,
            pady=6,
            cursor="hand2",
            command=self.save_current_topic
        )
        self.btn_save.pack(side="left", padx=(0, 8))

        btn_prev = tk.Button(
            left_box,
            text="⬅ Previous",
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.TEXT_PRIMARY,
            bd=0,
            padx=10,
            pady=6,
            cursor="hand2",
            command=self.prev_topic
        )
        btn_prev.pack(side="left", padx=4)

        btn_next = tk.Button(
            left_box,
            text="Next ➡",
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.TEXT_PRIMARY,
            bd=0,
            padx=10,
            pady=6,
            cursor="hand2",
            command=self.next_topic
        )
        btn_next.pack(side="left", padx=4)

        btn_undo = tk.Button(
            left_box,
            text="↩ Undo (Ctrl+Z)",
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.TEXT_PRIMARY,
            bd=0,
            padx=8,
            pady=6,
            cursor="hand2",
            command=self.undo_action
        )
        btn_undo.pack(side="left", padx=4)

        btn_redo = tk.Button(
            left_box,
            text="↪ Redo (Ctrl+Y)",
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.TEXT_PRIMARY,
            bd=0,
            padx=8,
            pady=6,
            cursor="hand2",
            command=self.redo_action
        )
        btn_redo.pack(side="left", padx=4)

        btn_revert = tk.Button(
            left_box,
            text="🔄 Revert Topic",
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.TEXT_MUTED,
            bd=0,
            padx=8,
            pady=6,
            cursor="hand2",
            command=self.revert_current_topic
        )
        btn_revert.pack(side="left", padx=8)

        btn_auto_all = tk.Button(
            left_box,
            text="⚡ Auto-Format All",
            font=theme.FONT_BODY,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.GOLD_LIGHT,
            bd=0,
            padx=10,
            pady=6,
            cursor="hand2",
            command=self.auto_format_all_explanations_dialog
        )
        btn_auto_all.pack(side="left", padx=4)

        # Right: Backup & Exports
        right_box = tk.Frame(bottom_frame, bg=theme.BG_PANEL)
        right_box.pack(side="right", padx=10, pady=8)

        btn_backup = tk.Button(
            right_box,
            text="🛡 Backup Now",
            font=theme.FONT_BODY,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.GOLD_LIGHT,
            bd=0,
            padx=10,
            pady=6,
            cursor="hand2",
            command=self.create_manual_backup
        )
        btn_backup.pack(side="left", padx=4)

        btn_exp_docx = tk.Button(
            right_box,
            text="📄 Export DOCX",
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.CYAN,
            bd=0,
            padx=10,
            pady=6,
            cursor="hand2",
            command=self.export_docx_dialog
        )
        btn_exp_docx.pack(side="left", padx=4)

        btn_exp_pdf = tk.Button(
            right_box,
            text="📕 Export PDF",
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.CYAN,
            bd=0,
            padx=10,
            pady=6,
            cursor="hand2",
            command=self.export_pdf_dialog
        )
        btn_exp_pdf.pack(side="left", padx=4)

        btn_exp_md = tk.Button(
            right_box,
            text="📝 Export MD",
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.CYAN,
            bd=0,
            padx=10,
            pady=6,
            cursor="hand2",
            command=self.export_md_dialog
        )
        btn_exp_md.pack(side="left", padx=4)

    def _bind_shortcuts(self):
        self.root.bind("<Control-s>", lambda e: self.save_current_topic())
        self.root.bind("<Control-b>", lambda e: self.create_manual_backup())
        self.root.bind("<Control-o>", lambda e: self.open_book_dialog())
        self.root.bind("<Control-Left>", lambda e: self.prev_topic())
        self.root.bind("<Control-Right>", lambda e: self.next_topic())
        self.root.bind("<Control-f>", lambda e: self.topic_selector.search_entry.focus_set())
        self.root.bind("<Control-z>", lambda e: self.undo_action())
        self.root.bind("<Control-y>", lambda e: self.redo_action())
        self.root.bind("<Control-Shift-Z>", lambda e: self.redo_action())

    def undo_action(self):
        self.concept_editor.undo()

    def redo_action(self):
        self.concept_editor.redo()

    def _auto_load_default_book(self):
        """Automatically checks default book paths and loads if available."""
        for candidate in DEFAULT_BOOK_CANDIDATES:
            if os.path.exists(candidate):
                self._load_book_path(candidate)
                return

    def open_book_dialog(self):
        path = filedialog.askopenfilename(
            title="Open Existing Book DOCX",
            filetypes=[("Word Document", "*.docx"), ("All files", "*.*")]
        )
        if path:
            self._load_book_path(path)

    def reload_book(self):
        if self.engine.docx_path:
            self._load_book_path(self.engine.docx_path)

    def _load_book_path(self, path):
        # Progress overlay / status
        self.lbl_file_status.config(text=f"Loading: {os.path.basename(path)}...", fg=theme.YELLOW)
        self.root.update_idletasks()

        def on_index_ready(topics):
            # Instant display callback (< 10ms with cache!)
            self.root.after(0, lambda: self._on_index_loaded(topics))

        def worker():
            try:
                self.engine.load_book(path, on_index_ready=on_index_ready)
                self.root.after(0, self._on_book_loaded_success)
            except Exception as e:
                self.root.after(0, lambda: self._on_book_loaded_error(str(e)))

        threading.Thread(target=worker, daemon=True).start()

    def _on_index_loaded(self, topics):
        # Displays the 511 topics instantly before background docx loading completes
        self.lbl_file_status.config(
            text=f"Indexed: {os.path.basename(self.engine.docx_path)} ({len(topics)} topics)",
            fg=theme.CYAN
        )
        self.topic_selector.set_topics(topics)
        self._update_overall_stats()

    def _on_book_loaded_success(self):
        self.lbl_file_status.config(
            text=f"Loaded: {os.path.basename(self.engine.docx_path)} ({len(self.engine.topics)} topics)",
            fg=theme.GREEN
        )
        self.topic_selector.set_topics(self.engine.topics)
        self._update_overall_stats()

        # Select first topic if none selected yet
        if not self.current_topic_id and self.engine.topics:
            self.topic_selector.select_topic(self.engine.topics[0]["id"])

    def _on_book_loaded_error(self, err_msg):
        self.lbl_file_status.config(text="Failed to load document", fg=theme.RED)
        messagebox.showerror("Book Load Error", f"Could not load DOCX book:\n{err_msg}")

    def _on_topic_selected(self, topic_id):
        # Check unsaved changes prompt
        if self.has_unsaved_changes and self.current_topic_id and self.current_topic_id != topic_id:
            ans = messagebox.askyesnocancel(
                "Unsaved Changes",
                f"Topic {self.current_topic_id} has unsaved changes.\nDo you want to save before switching?"
            )
            if ans is True:
                self.save_current_topic()
            elif ans is None:
                # Cancel switch: reselect old topic
                self.topic_selector.select_topic(self.current_topic_id)
                return

        self.current_topic_id = topic_id
        topic = self.engine.get_topic(topic_id)
        if not topic:
            return

        # Update banner
        self.lbl_sel_topic.config(text=f"SELECTED TOPIC:  {topic['display_name']}")
        hint_text = f"Analogy / Concept Hook: {topic['hint']}" if topic['hint'] else "Analogy / Concept Hook: Standard Textbook Concept"
        self.lbl_sel_hint.config(text=hint_text)

        # Load content from docx
        explanation, pil_img, img_info = self.engine.get_topic_content(topic_id)
        self.concept_editor.set_content(explanation)
        self.infographic_viewer.set_image(pil_img, img_info)

        self.has_unsaved_changes = False
        self.status_card.update_topic(topic, has_unsaved_changes=False)

    def _on_content_changed(self):
        self.has_unsaved_changes = True
        topic = self.engine.get_topic(self.current_topic_id)
        if topic:
            self.status_card.update_topic(topic, has_unsaved_changes=True)

    def save_current_topic(self):
        if not self.current_topic_id:
            messagebox.showinfo("No Topic Selected", "Please select a topic to save.")
            return

        topic = self.engine.get_topic(self.current_topic_id)
        # Automatically auto-format editor text to guarantee clean formatting on every save
        self.concept_editor.auto_format_text()
        new_explanation = self.concept_editor.get_content()
        new_img_path = self.infographic_viewer.get_new_image_path()
        remove_img = self.infographic_viewer.is_remove_requested()

        self.lbl_file_status.config(text="Saving topic to book...", fg=theme.YELLOW)
        self.root.update_idletasks()

        try:
            backup_path = self.engine.save_topic_content(
                self.current_topic_id,
                new_explanation=new_explanation,
                new_image_path=new_img_path,
                remove_image=remove_img
            )

            self.has_unsaved_changes = False
            self.status_card.update_topic(topic, has_unsaved_changes=False)
            self._update_overall_stats()
            self.topic_selector.rebuild_tree()

            # Refresh image display if new image was applied
            _, pil_img, img_info = self.engine.get_topic_content(self.current_topic_id)
            self.infographic_viewer.set_image(pil_img, img_info)

            self.lbl_file_status.config(text=f"✓ Topic {self.current_topic_id} Saved! Backup created.", fg=theme.GREEN)

            # Auto clear status message after 3 seconds
            self.root.after(4000, lambda: self.lbl_file_status.config(
                text=f"Loaded: {os.path.basename(self.engine.docx_path)}", fg=theme.GREEN
            ))

        except Exception as e:
            self.lbl_file_status.config(text="Save Failed!", fg=theme.RED)
            messagebox.showerror("Save Error", f"Failed to save topic:\n{e}")

    def revert_current_topic(self):
        if not self.current_topic_id:
            return
        if messagebox.askyesno("Revert Changes", f"Revert all unsaved changes for Topic {self.current_topic_id}?"):
            self._on_topic_selected(self.current_topic_id)

    def prev_topic(self):
        self.topic_selector.select_prev()

    def next_topic(self):
        self.topic_selector.select_next()

    def _update_overall_stats(self):
        stats = self.engine.get_statistics()
        self.status_card.update_statistics(stats)

    def create_manual_backup(self):
        if not self.engine.docx_path:
            return
        try:
            bak_path = self.engine.backup_mgr.create_backup(reason="manual")
            messagebox.showinfo("Backup Created", f"Safety backup successfully created at:\n\n{bak_path}")
        except Exception as e:
            messagebox.showerror("Backup Failed", f"Could not create backup:\n{e}")

    def auto_format_all_explanations_dialog(self):
        if not self.engine.docx_path:
            messagebox.showinfo("No Book Loaded", "Please load a book DOCX first.")
            return

        ans = messagebox.askyesno(
            "Auto-Format All Explanations",
            "Do you want to automatically standardize ALL topic explanations across the entire book to Times New Roman textbook format?\n\n"
            "• Every explanation (both existing and new) will follow standard book hierarchy.\n"
            "• All fonts will be converted to Times New Roman (Latin, Hindi, Symbols).\n"
            "• Numbered headings, bullet points, and spacing will be standardized.\n"
            "• An automatic safety backup will be created before modifying.\n\n"
            "Proceed with Auto-Format?"
        )
        if not ans:
            return

        self.lbl_file_status.config(text="Auto-formatting all topic explanations to Times New Roman...", fg=theme.YELLOW)
        self.root.update_idletasks()

        def worker():
            try:
                def progress(pct, msg):
                    self.root.after(0, lambda: self.lbl_file_status.config(text=f"Auto-formatting: {pct}% - {msg}", fg=theme.YELLOW))

                count, bak_path = self.engine.format_all_existing_explanations(progress_cb=progress)
                
                def on_done():
                    self.lbl_file_status.config(text=f"✓ Auto-formatted {count} topics to Times New Roman!", fg=theme.GREEN)
                    self._update_overall_stats()
                    self.topic_selector.rebuild_tree()
                    if self.current_topic_id:
                        self._on_topic_selected(self.current_topic_id)
                    messagebox.showinfo(
                        "Auto-Format Complete",
                        f"Successfully formatted {count} topic explanations across the entire book to Times New Roman!\n\n"
                        f"Safety backup created at:\n{bak_path}"
                    )

                self.root.after(0, on_done)
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Auto-Format Failed", f"Auto-format encountered an error:\n{e}"))
                self.root.after(0, lambda: self.lbl_file_status.config(text="Auto-Format Failed", fg=theme.RED))

        threading.Thread(target=worker, daemon=True).start()

    def batch_import_infographics_dialog(self):
        if not self.engine.docx_path:
            messagebox.showinfo("No Book Loaded", "Please load a book DOCX first.")
            return

        default_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "infographics")
        if not os.path.exists(default_folder):
            os.makedirs(default_folder, exist_ok=True)

        dlg = tk.Toplevel(self.root)
        dlg.title("🖼️ Batch Auto-Attach Infographics — Genius Trading Wallah")
        dlg.geometry("900x640")
        dlg.minsize(780, 520)
        dlg.configure(bg=theme.BG_DARK)
        dlg.transient(self.root)
        dlg.grab_set()

        # 1. Header Banner
        hdr_frame = tk.Frame(dlg, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        hdr_frame.pack(fill="x", padx=12, pady=10)

        lbl_t = tk.Label(
            hdr_frame,
            text="🖼️ BATCH INFOGRAPHIC MATCHER & INSERTER",
            font=theme.FONT_TITLE,
            fg=theme.GOLD,
            bg=theme.BG_PANEL
        )
        lbl_t.pack(anchor="w", padx=14, pady=(10, 2))

        lbl_desc = tk.Label(
            hdr_frame,
            text="Automatically matches image filenames (e.g. '1.24.png', 'Buyer और Seller.png', 'Topic 1.25.jpg') to book topics\nand inserts them with exact 6.12″ page-fitted dimensions. Automatic safety backup is created first.",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_SECONDARY,
            bg=theme.BG_PANEL,
            justify="left"
        )
        lbl_desc.pack(anchor="w", padx=14, pady=(0, 10))

        # 2. Folder Selection Frame
        f_frame = tk.Frame(dlg, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        f_frame.pack(fill="x", padx=12, pady=(0, 10))

        lbl_dir = tk.Label(
            f_frame,
            text="📁 Images Folder:",
            font=theme.FONT_BODY_BOLD,
            fg=theme.GOLD_LIGHT,
            bg=theme.BG_PANEL
        )
        lbl_dir.pack(side="left", padx=(12, 6), pady=10)

        var_folder = tk.StringVar(value=default_folder)
        ent_folder = tk.Entry(
            f_frame,
            textvariable=var_folder,
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.TEXT_PRIMARY,
            insertbackground="white",
            bd=1,
            relief="solid",
            highlightbackground=theme.BORDER
        )
        ent_folder.pack(side="left", fill="x", expand=True, padx=6, pady=10)

        def browse_folder():
            chosen = filedialog.askdirectory(initialdir=var_folder.get(), title="Select Infographics Folder")
            if chosen:
                var_folder.set(os.path.abspath(chosen))
                scan_action()

        def open_in_explorer():
            folder = var_folder.get()
            if os.path.exists(folder):
                os.startfile(folder)
            else:
                os.makedirs(folder, exist_ok=True)
                os.startfile(folder)

        btn_browse = tk.Button(
            f_frame,
            text="📂 Browse...",
            font=theme.FONT_SMALL,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.TEXT_PRIMARY,
            bd=0,
            padx=8,
            pady=4,
            cursor="hand2",
            command=browse_folder
        )
        btn_browse.pack(side="left", padx=4, pady=10)

        btn_explore = tk.Button(
            f_frame,
            text="📁 Open in Explorer",
            font=theme.FONT_SMALL,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.CYAN,
            bd=0,
            padx=8,
            pady=4,
            cursor="hand2",
            command=open_in_explorer
        )
        btn_explore.pack(side="left", padx=(4, 12), pady=10)

        # 3. Scan & Match Control Bar
        scan_bar = tk.Frame(dlg, bg=theme.BG_DARK)
        scan_bar.pack(fill="x", padx=12, pady=(0, 6))

        lbl_scan_info = tk.Label(
            scan_bar,
            text="Ready to scan. Drop images into the folder or click 'Scan & Match Images'.",
            font=theme.FONT_BODY,
            fg=theme.TEXT_SECONDARY,
            bg=theme.BG_DARK
        )
        lbl_scan_info.pack(side="left", pady=4)

        current_scan_result = {"matched": [], "unmatched": [], "total_images": 0}

        # 4. Preview Treeview
        tree_frame = tk.Frame(dlg, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        tree_frame.pack(fill="both", expand=True, padx=12, pady=(0, 10))

        cols = ("status", "filename", "topic_id", "topic_title", "reason")
        tree = ttk.Treeview(tree_frame, columns=cols, show="headings", selectmode="browse")

        tree.heading("status", text="Match Status")
        tree.heading("filename", text="Image Filename")
        tree.heading("topic_id", text="Topic ID")
        tree.heading("topic_title", text="Book Topic Title")
        tree.heading("reason", text="Match Method")

        tree.column("status", width=110, anchor="center")
        tree.column("filename", width=220, anchor="w")
        tree.column("topic_id", width=80, anchor="center")
        tree.column("topic_title", width=280, anchor="w")
        tree.column("reason", width=150, anchor="w")

        v_scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=v_scroll.set)
        tree.pack(side="left", fill="both", expand=True, padx=(4, 0), pady=4)
        v_scroll.pack(side="right", fill="y", pady=4)

        # 5. Bottom Action Bar
        bot_frame = tk.Frame(dlg, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        bot_frame.pack(fill="x", padx=12, pady=(0, 12))

        prog_bar = ttk.Progressbar(bot_frame, orient="horizontal", mode="determinate")
        prog_bar.pack(fill="x", padx=12, pady=(8, 4))

        lbl_bot_status = tk.Label(
            bot_frame,
            text="0 images matched. Click 'Scan & Match Images' to check folder.",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_SECONDARY,
            bg=theme.BG_PANEL
        )
        lbl_bot_status.pack(side="left", padx=12, pady=(0, 8))

        btn_attach_all = tk.Button(
            bot_frame,
            text="🚀 Attach Matched Infographics",
            font=theme.FONT_BODY_BOLD,
            bg=theme.GOLD,
            fg=theme.BG_DARK,
            bd=0,
            padx=14,
            pady=6,
            cursor="hand2",
            state="disabled"
        )
        btn_attach_all.pack(side="right", padx=12, pady=(0, 8))

        btn_rescan = tk.Button(
            bot_frame,
            text="🔄 Scan & Match Images",
            font=theme.FONT_BODY_BOLD,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.GOLD_LIGHT,
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2"
        )
        btn_rescan.pack(side="right", padx=4, pady=(0, 8))

        def scan_action():
            folder = var_folder.get().strip()
            if not os.path.exists(folder):
                messagebox.showerror("Folder Not Found", f"Folder does not exist:\n{folder}", parent=dlg)
                return

            try:
                res = self.engine.scan_infographics_folder(folder)
                current_scan_result.clear()
                current_scan_result.update(res)

                # Clear tree
                for item in tree.get_children():
                    tree.delete(item)

                for m in res["matched"]:
                    tree.insert("", "end", values=(
                        "✓ MATCHED",
                        m["filename"],
                        m["topic_id"],
                        m["topic_title"][:50],
                        m["reason"]
                    ), tags=("matched",))

                for u in res["unmatched"]:
                    tree.insert("", "end", values=(
                        "○ UNMATCHED",
                        u["filename"],
                        "-",
                        "No matching topic found (e.g. name it '1.24.png')",
                        "Check filename"
                    ), tags=("unmatched",))

                tree.tag_configure("matched", foreground=theme.GREEN)
                tree.tag_configure("unmatched", foreground=theme.RED)

                total = res["total_images"]
                matched_cnt = len(res["matched"])
                unmatched_cnt = len(res["unmatched"])

                lbl_scan_info.config(
                    text=f"Total images found: {total}  |  ✓ Matched: {matched_cnt}  |  ○ Unmatched: {unmatched_cnt}",
                    fg=theme.GOLD_LIGHT if matched_cnt > 0 else theme.YELLOW
                )

                lbl_bot_status.config(
                    text=f"{matched_cnt} of {total} images ready to be attached into DOCX book.",
                    fg=theme.CYAN if matched_cnt > 0 else theme.TEXT_MUTED
                )

                if matched_cnt > 0:
                    btn_attach_all.config(state="normal", bg=theme.GOLD, fg=theme.BG_DARK)
                else:
                    btn_attach_all.config(state="disabled", bg=theme.BG_HIGHLIGHT, fg=theme.TEXT_MUTED)

            except Exception as e:
                messagebox.showerror("Scan Error", f"Could not scan folder:\n{e}", parent=dlg)

        btn_rescan.config(command=scan_action)

        def attach_action():
            folder = var_folder.get().strip()
            matched_cnt = len(current_scan_result.get("matched", []))
            if matched_cnt == 0:
                messagebox.showinfo("No Images to Attach", "No matched images found to attach.", parent=dlg)
                return

            ans = messagebox.askyesno(
                "Confirm Batch Infographic Import",
                f"Are you sure you want to attach {matched_cnt} infographics into the Master DOCX book?\n\n"
                f"• An automatic safety backup will be created first.\n"
                f"• All images will be sized to 6.12″ width preserving aspect ratio.\n"
                f"• Changes will be saved cleanly to your Master Book.",
                parent=dlg
            )
            if not ans:
                return

            btn_attach_all.config(state="disabled")
            btn_rescan.config(state="disabled")
            btn_browse.config(state="disabled")

            def worker():
                try:
                    def progress(pct, msg):
                        dlg.after(0, lambda: (
                            prog_bar.config(value=pct),
                            lbl_bot_status.config(text=f"{pct}% — {msg}", fg=theme.YELLOW)
                        ))

                    import_res = self.engine.batch_import_infographics(folder, progress_cb=progress)

                    def on_done():
                        c = import_res["matched_count"]
                        bak = import_res["backup_path"]
                        prog_bar.config(value=100)
                        lbl_bot_status.config(
                            text=f"✓ Successfully attached {c} infographics!",
                            fg=theme.GREEN
                        )
                        self.lbl_file_status.config(
                            text=f"✓ Attached {c} infographics to Master Book!",
                            fg=theme.GREEN
                        )
                        self._update_overall_stats()
                        self.topic_selector.rebuild_tree()

                        if self.current_topic_id:
                            self._on_topic_selected(self.current_topic_id)

                        messagebox.showinfo(
                            "Batch Import Successful",
                            f"Successfully attached {c} infographics into the Master Book!\n\n"
                            f"Safety backup created at:\n{bak}",
                            parent=dlg
                        )
                        dlg.destroy()

                    dlg.after(0, on_done)
                except Exception as e:
                    dlg.after(0, lambda: (
                        messagebox.showerror("Import Error", f"Batch import encountered an error:\n{e}", parent=dlg),
                        btn_attach_all.config(state="normal"),
                        btn_rescan.config(state="normal"),
                        btn_browse.config(state="normal")
                    ))

            threading.Thread(target=worker, daemon=True).start()

        btn_attach_all.config(command=attach_action)

        # Automatically trigger initial scan if default folder has images
        dlg.after(150, scan_action)


    def compress_docx_dialog(self):
        default_file = self.engine.docx_path or ""
        if not default_file or not os.path.exists(default_file):
            for cand in DEFAULT_BOOK_CANDIDATES:
                if os.path.exists(cand):
                    default_file = cand
                    break

        dlg = tk.Toplevel(self.root)
        dlg.title("🗜️ Compress & Optimize Book DOCX — Genius Trading Wallah")
        dlg.geometry("760x480")
        dlg.minsize(680, 420)
        dlg.configure(bg=theme.BG_DARK)
        dlg.transient(self.root)
        dlg.grab_set()

        hdr = tk.Frame(dlg, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        hdr.pack(fill="x", padx=12, pady=10)

        lbl_t = tk.Label(
            hdr,
            text="🗜️ SMART DOCX COMPRESSOR & OPTIMIZER",
            font=theme.FONT_TITLE,
            fg=theme.GOLD,
            bg=theme.BG_PANEL
        )
        lbl_t.pack(anchor="w", padx=14, pady=(10, 2))

        lbl_desc = tk.Label(
            hdr,
            text="Reduces heavy 1 GB DOCX documents down to ~80-120 MB (85-90% smaller) with zero loss in text clarity.\nOptimizes embedded infographics for fast Google Drive uploads and instant PDF rendering without freezing.",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_SECONDARY,
            bg=theme.BG_PANEL,
            justify="left"
        )
        lbl_desc.pack(anchor="w", padx=14, pady=(0, 10))

        # File Selection Frame
        f_frame = tk.Frame(dlg, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        f_frame.pack(fill="x", padx=12, pady=(0, 10))

        lbl_f = tk.Label(f_frame, text="📄 Target DOCX:", font=theme.FONT_BODY_BOLD, fg=theme.GOLD_LIGHT, bg=theme.BG_PANEL)
        lbl_f.pack(side="left", padx=(12, 6), pady=10)

        var_target = tk.StringVar(value=default_file)
        ent_file = tk.Entry(
            f_frame,
            textvariable=var_target,
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.TEXT_PRIMARY,
            insertbackground="white",
            bd=1,
            relief="solid",
            highlightbackground=theme.BORDER
        )
        ent_file.pack(side="left", fill="x", expand=True, padx=6, pady=10)

        def browse_docx():
            chosen = filedialog.askopenfilename(
                title="Select DOCX File to Compress",
                filetypes=[("Word Document", "*.docx")],
                initialdir=os.path.dirname(var_target.get()) if var_target.get() else None
            )
            if chosen:
                var_target.set(os.path.abspath(chosen))
                update_file_info()

        btn_b = tk.Button(
            f_frame,
            text="📂 Browse...",
            font=theme.FONT_SMALL,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.TEXT_PRIMARY,
            bd=0,
            padx=8,
            pady=4,
            cursor="hand2",
            command=browse_docx
        )
        btn_b.pack(side="left", padx=(4, 12), pady=10)

        # File details box
        box_info = tk.Frame(dlg, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        box_info.pack(fill="x", padx=12, pady=(0, 10))

        lbl_info_text = tk.Label(
            box_info,
            text="Current Size: Calculating...",
            font=theme.FONT_BODY,
            fg=theme.TEXT_PRIMARY,
            bg=theme.BG_PANEL,
            justify="left"
        )
        lbl_info_text.pack(anchor="w", padx=14, pady=8)

        def update_file_info():
            p = var_target.get().strip()
            if os.path.exists(p):
                mb = os.path.getsize(p) / (1024 * 1024)
                lbl_info_text.config(
                    text=f"Current Size: {mb:.1f} MB  ({os.path.basename(p)})\n"
                         f"Estimated Compressed Size: ~{max(15.0, mb * 0.15):.1f} MB (Saves ~{mb * 0.85:.1f} MB!)",
                    fg=theme.CYAN if mb > 100 else theme.GREEN
                )
            else:
                lbl_info_text.config(text="File does not exist. Please browse to select a valid .docx file.", fg=theme.RED)

        update_file_info()

        # Bottom Frame
        bot = tk.Frame(dlg, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        bot.pack(fill="x", padx=12, pady=(0, 10))

        prog = ttk.Progressbar(bot, orient="horizontal", mode="determinate")
        prog.pack(fill="x", padx=12, pady=(8, 4))

        lbl_status = tk.Label(bot, text="Ready. Click 'Start Compression' to begin.", font=theme.FONT_SMALL, fg=theme.TEXT_SECONDARY, bg=theme.BG_PANEL)
        lbl_status.pack(side="left", padx=12, pady=(0, 8))

        btn_start = tk.Button(
            bot,
            text="⚡ Start Compression",
            font=theme.FONT_BODY_BOLD,
            bg=theme.GOLD,
            fg=theme.BG_DARK,
            bd=0,
            padx=14,
            pady=6,
            cursor="hand2"
        )
        btn_start.pack(side="right", padx=12, pady=(0, 8))

        def start_compression():
            target_p = var_target.get().strip()
            if not os.path.exists(target_p):
                messagebox.showerror("File Not Found", "Selected file does not exist.", parent=dlg)
                return

            from compress_docx import compress_docx_images

            btn_start.config(state="disabled")
            btn_b.config(state="disabled")

            def worker():
                try:
                    def progress(pct, msg):
                        dlg.after(0, lambda: (
                            prog.config(value=pct),
                            lbl_status.config(text=f"{pct}% — {msg}", fg=theme.YELLOW)
                        ))

                    res = compress_docx_images(target_p, progress_cb=progress)

                    def on_done():
                        prog.config(value=100)
                        lbl_status.config(text=f"✓ Compressed by {res['pct_saved']}%!", fg=theme.GREEN)
                        ans = messagebox.askyesno(
                            "Compression Complete!",
                            f"Successfully compressed DOCX!\n\n"
                            f"• Original Size   : {res['original_size_mb']} MB\n"
                            f"• Compressed Size : {res['compressed_size_mb']} MB\n"
                            f"• Saved Space     : {res['saved_mb']} MB ({res['pct_saved']}% smaller!)\n"
                            f"• Saved To        : {res['output_path']}\n\n"
                            f"Would you like to load this optimized book into the editor right now?",
                            parent=dlg
                        )
                        if ans:
                            self.open_book_file(res['output_path'])
                        dlg.destroy()

                    dlg.after(0, on_done)
                except Exception as e:
                    dlg.after(0, lambda: (
                        messagebox.showerror("Compression Error", f"Compression failed:\n{e}", parent=dlg),
                        btn_start.config(state="normal"),
                        btn_b.config(state="normal")
                    ))

            threading.Thread(target=worker, daemon=True).start()

        btn_start.config(command=start_compression)


    def export_docx_dialog(self):
        if not self.engine.docx_path:
            return
        target = filedialog.asksaveasfilename(
            title="Export DOCX Book",
            defaultextension=".docx",
            filetypes=[("Word Document", "*.docx")]
        )
        if target:
            try:
                self.exporter.export_docx(target)
                messagebox.showinfo("Export Successful", f"DOCX Book exported successfully to:\n{target}")
            except Exception as e:
                messagebox.showerror("Export Failed", f"Export failed:\n{e}")

    def export_pdf_dialog(self):
        if not self.engine.docx_path:
            return
        target = filedialog.asksaveasfilename(
            title="Export PDF Book",
            defaultextension=".pdf",
            filetypes=[("PDF Document", "*.pdf")]
        )
        if target:
            self.lbl_file_status.config(text="Generating PDF...", fg=theme.YELLOW)
            self.root.update_idletasks()

            def worker():
                try:
                    self.exporter.export_pdf(target)
                    self.root.after(0, lambda: messagebox.showinfo("Export Successful", f"PDF exported successfully to:\n{target}"))
                    self.root.after(0, lambda: self.lbl_file_status.config(text="PDF Exported!", fg=theme.GREEN))
                except Exception as e:
                    self.root.after(0, lambda: messagebox.showerror("PDF Export Failed", f"Export failed:\n{e}"))
                    self.root.after(0, lambda: self.lbl_file_status.config(text="PDF Export Failed", fg=theme.RED))

            threading.Thread(target=worker, daemon=True).start()

    def export_md_dialog(self):
        if not self.engine.docx_path:
            return
        target = filedialog.asksaveasfilename(
            title="Export Markdown Book",
            defaultextension=".md",
            filetypes=[("Markdown Document", "*.md")]
        )
        if target:
            try:
                self.exporter.export_markdown(target)
                messagebox.showinfo("Export Successful", f"Markdown exported successfully to:\n{target}")
            except Exception as e:
                messagebox.showerror("Export Failed", f"Export failed:\n{e}")


def main():
    root = tk.Tk()
    app = GeniusBookEditorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
