"""
concept_editor.py - Textbook-style explanation editor for '◆ CORE CONCEPT'.
Provides structured section template shortcuts and clean multi-line editing.
"""

import tkinter as tk
from tkinter import ttk
import theme


class ConceptEditorWidget(tk.Frame):
    def __init__(self, parent, on_change_cb=None):
        super().__init__(parent, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        self.on_change_cb = on_change_cb
        self._build_ui()

    def _build_ui(self):
        # Header bar
        hdr_frame = tk.Frame(self, bg=theme.BG_PANEL)
        hdr_frame.pack(fill="x", padx=12, pady=(10, 4))

        lbl_title = tk.Label(
            hdr_frame,
            text="◆ CORE CONCEPT EXPLANATION",
            font=theme.FONT_SUBTITLE,
            fg=theme.GOLD,
            bg=theme.BG_PANEL
        )
        lbl_title.pack(side="left")

        lbl_desc = tk.Label(
            hdr_frame,
            text="(Inserts directly into this topic's existing ◆ Core Concept box)",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_MUTED,
            bg=theme.BG_PANEL
        )
        lbl_desc.pack(side="left", padx=8)

        # Template Buttons Bar
        tmpl_frame = tk.Frame(self, bg=theme.BG_PANEL)
        tmpl_frame.pack(fill="x", padx=12, pady=(0, 6))

        lbl_quick = tk.Label(
            tmpl_frame,
            text="Textbook Sections:",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_SECONDARY,
            bg=theme.BG_PANEL
        )
        lbl_quick.pack(side="left", padx=(0, 6))

        templates = [
            ("Concept / Definition", "Concept / Definition:\n[Enter precise definition here]\n\n"),
            ("Simple Explanation", "Simple Explanation:\n[Enter simple analogy / intuitive explanation]\n\n"),
            ("How It Works", "How It Works:\n• Point 1: ...\n• Point 2: ...\n\n"),
            ("Example", "Example:\n[Step-by-step trading or real-life example]\n\n"),
            ("Important Points", "Important Points:\n1. ...\n2. ...\n\n"),
            ("Key Takeaway", "Key Takeaway:\n[1-2 sentence core conclusion]\n\n"),
        ]

        for label, snippet in templates:
            btn = tk.Button(
                tmpl_frame,
                text=f"+ {label}",
                font=theme.FONT_SMALL,
                bg=theme.BG_INPUT,
                fg=theme.TEXT_PRIMARY,
                activebackground=theme.BG_HIGHLIGHT,
                activeforeground=theme.GOLD,
                bd=0,
                padx=6,
                pady=2,
                cursor="hand2",
                command=lambda s=snippet: self.insert_template(s)
            )
            btn.pack(side="left", padx=2)

        btn_full_tmpl = tk.Button(
            tmpl_frame,
            text="📑 Full Template",
            font=theme.FONT_SMALL,
            bg=theme.BG_HIGHLIGHT,
            fg=theme.GOLD_LIGHT,
            bd=0,
            padx=8,
            pady=2,
            cursor="hand2",
            command=self.insert_full_template
        )
        # Formatting Tools Bar (Times New Roman & Textbook Styles)
        fmt_frame = tk.Frame(self, bg=theme.BG_PANEL)
        fmt_frame.pack(fill="x", padx=12, pady=(0, 6))

        lbl_font_badge = tk.Label(
            fmt_frame,
            text="🖋 Font: Times New Roman (11pt Book Standard)",
            font=theme.FONT_SMALL,
            fg=theme.GOLD_LIGHT,
            bg=theme.BG_HIGHLIGHT,
            padx=8,
            pady=2
        )
        lbl_font_badge.pack(side="left", padx=(0, 8))

        btn_b = tk.Button(
            fmt_frame, text=" B ", font=("Times New Roman", 10, "bold"),
            bg=theme.BG_INPUT, fg=theme.TEXT_PRIMARY, bd=0, padx=6, pady=1, cursor="hand2",
            command=self.wrap_bold
        )
        btn_b.pack(side="left", padx=2)

        btn_i = tk.Button(
            fmt_frame, text=" I ", font=("Times New Roman", 10, "italic"),
            bg=theme.BG_INPUT, fg=theme.TEXT_PRIMARY, bd=0, padx=6, pady=1, cursor="hand2",
            command=self.wrap_italic
        )
        btn_i.pack(side="left", padx=2)

        btn_h1 = tk.Button(
            fmt_frame, text="H1 Title", font=theme.FONT_SMALL,
            bg=theme.BG_INPUT, fg=theme.CYAN, bd=0, padx=6, pady=1, cursor="hand2",
            command=self.insert_h1
        )
        btn_h1.pack(side="left", padx=2)

        btn_h2 = tk.Button(
            fmt_frame, text="H2 Section", font=theme.FONT_SMALL,
            bg=theme.BG_INPUT, fg=theme.CYAN, bd=0, padx=6, pady=1, cursor="hand2",
            command=self.insert_h2
        )
        btn_h2.pack(side="left", padx=2)

        btn_bullet = tk.Button(
            fmt_frame, text="• Bullet", font=theme.FONT_SMALL,
            bg=theme.BG_INPUT, fg=theme.TEXT_PRIMARY, bd=0, padx=6, pady=1, cursor="hand2",
            command=lambda: self.insert_template("• ")
        )
        btn_bullet.pack(side="left", padx=2)

        btn_num = tk.Button(
            fmt_frame, text="1. Number", font=theme.FONT_SMALL,
            bg=theme.BG_INPUT, fg=theme.TEXT_PRIMARY, bd=0, padx=6, pady=1, cursor="hand2",
            command=lambda: self.insert_template("1. ")
        )
        btn_num.pack(side="left", padx=2)

        btn_auto_fmt = tk.Button(
            fmt_frame, text="✨ Auto-Format Topic", font=theme.FONT_SMALL,
            bg=theme.BG_HIGHLIGHT, fg=theme.GOLD_LIGHT, bd=0, padx=8, pady=1, cursor="hand2",
            command=self.auto_format_text
        )
        btn_auto_fmt.pack(side="right")

        # Main Text Editor with Line Numbers / Scrollbar
        editor_container = tk.Frame(self, bg=theme.BG_INPUT, bd=1, relief="solid", highlightbackground=theme.BORDER)
        editor_container.pack(fill="both", expand=True, padx=12, pady=(0, 8))

        self.text_editor = tk.Text(
            editor_container,
            font=("Times New Roman", 12),
            bg=theme.BG_INPUT,
            fg=theme.TEXT_PRIMARY,
            insertbackground=theme.GOLD,
            selectbackground=theme.BG_HIGHLIGHT,
            selectforeground=theme.GOLD_LIGHT,
            wrap="word",
            undo=True,
            bd=0,
            padx=12,
            pady=10
        )
        self.text_editor.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(editor_container, orient="vertical", command=self.text_editor.yview)
        scrollbar.pack(side="right", fill="y")
        self.text_editor.configure(yscrollcommand=scrollbar.set)

        self.text_editor.bind("<<Modified>>", self._on_text_modified)
        self.text_editor.bind("<KeyRelease>", self._update_stats)

        # Bottom Bar: Stats and Quick Tools
        btm_frame = tk.Frame(self, bg=theme.BG_PANEL)
        btm_frame.pack(fill="x", padx=12, pady=(0, 8))

        self.lbl_stats = tk.Label(
            btm_frame,
            text="0 words | 0 characters | 0 lines",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_MUTED,
            bg=theme.BG_PANEL
        )
        self.lbl_stats.pack(side="left")

        # Undo / Redo controls in editor
        self.btn_undo = tk.Button(
            btm_frame,
            text="↩ Undo",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_PRIMARY,
            bg=theme.BG_HIGHLIGHT,
            bd=0,
            padx=8,
            pady=2,
            cursor="hand2",
            command=self.undo
        )
        self.btn_undo.pack(side="left", padx=(12, 2))

        self.btn_redo = tk.Button(
            btm_frame,
            text="↪ Redo",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_PRIMARY,
            bg=theme.BG_HIGHLIGHT,
            bd=0,
            padx=8,
            pady=2,
            cursor="hand2",
            command=self.redo
        )
        self.btn_redo.pack(side="left", padx=2)

        btn_clear = tk.Button(
            btm_frame,
            text="Clear Editor",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_MUTED,
            bg=theme.BG_PANEL,
            bd=0,
            cursor="hand2",
            command=self.clear
        )
        btn_clear.pack(side="right", padx=4)

        btn_paste = tk.Button(
            btm_frame,
            text="📋 Paste from Clipboard",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_SECONDARY,
            bg=theme.BG_INPUT,
            bd=0,
            padx=6,
            cursor="hand2",
            command=self.paste_from_clipboard
        )
        btn_paste.pack(side="right", padx=4)

        # Bind shortcuts directly on editor
        self.text_editor.bind("<Control-z>", lambda e: self._shortcut_undo())
        self.text_editor.bind("<Control-y>", lambda e: self._shortcut_redo())
        self.text_editor.bind("<Control-Shift-Z>", lambda e: self._shortcut_redo())

    def _shortcut_undo(self):
        self.undo()
        return "break"

    def _shortcut_redo(self):
        self.redo()
        return "break"

    def undo(self):
        """Undo last text edit."""
        try:
            self.text_editor.edit_undo()
            self._update_stats()
            if self.on_change_cb:
                self.on_change_cb()
        except tk.TclError:
            pass

    def redo(self):
        """Redo last undone text edit."""
        try:
            self.text_editor.edit_redo()
            self._update_stats()
            if self.on_change_cb:
                self.on_change_cb()
        except tk.TclError:
            pass

    def _on_text_modified(self, event=None):
        if self.text_editor.edit_modified():
            self._update_stats()
            self.text_editor.edit_modified(False)
            if self.on_change_cb:
                self.on_change_cb()

    def _update_stats(self, event=None):
        content = self.get_content().strip()
        words = len(content.split()) if content else 0
        chars = len(content)
        lines = len(content.split("\n")) if content else 0
        self.lbl_stats.config(text=f"{words} words | {chars} characters | {lines} lines")

    def get_content(self):
        return self.text_editor.get("1.0", "end-1c")

    def set_content(self, text):
        self.text_editor.delete("1.0", "end")
        if text:
            self.text_editor.insert("1.0", text)
        self._update_stats()

    def clear(self):
        self.text_editor.delete("1.0", "end")
        self._update_stats()
        if self.on_change_cb:
            self.on_change_cb()

    def insert_template(self, snippet):
        self.text_editor.insert("insert", snippet)
        self.text_editor.focus_set()
        self._update_stats()
        if self.on_change_cb:
            self.on_change_cb()

    def wrap_bold(self):
        try:
            sel_start = self.text_editor.index("sel.first")
            sel_end = self.text_editor.index("sel.last")
            selected_text = self.text_editor.get(sel_start, sel_end)
            self.text_editor.delete(sel_start, sel_end)
            self.text_editor.insert(sel_start, f"**{selected_text}**")
        except tk.TclError:
            self.insert_template("**Bold Text**")

    def wrap_italic(self):
        try:
            sel_start = self.text_editor.index("sel.first")
            sel_end = self.text_editor.index("sel.last")
            selected_text = self.text_editor.get(sel_start, sel_end)
            self.text_editor.delete(sel_start, sel_end)
            self.text_editor.insert(sel_start, f"*{selected_text}*")
        except tk.TclError:
            self.insert_template("*Italic Text*")

    def insert_h1(self):
        self.insert_template("\n# [Topic Title]\n")

    def insert_h2(self):
        self.insert_template("\n1. [Section Title]\n")

    def insert_full_template(self):
        full = """# [Topic Title]

1. Trading की Definition
[Enter precise textbook definition here]

सरल शब्दों में:
[Explain in easy-to-understand terms with an intuitive analogy]

2. सबसे आसान उदाहरण — सब्ज़ी मंडी 🥔
[Step-by-step trading or real-life analogy]

3. Trading का Basic Flow
Market
   ↓
Analysis
   ↓
Buy / Sell Decision
   ↓
Profit / Loss

4. महत्वपूर्ण अंतर / Important Rules
• Rule 1: Always manage risk
• Rule 2: Determine entry, stop loss, and target

5. Key Takeaways 🧠
Trading = Price Movement को समझना + सही निर्णय लेना + Risk को Manage करना
"""
        current = self.get_content().strip()
        if not current:
            self.set_content(full)
        else:
            self.insert_template("\n" + full)

    def paste_from_clipboard(self):
        try:
            cb_text = self.clipboard_get()
            self.insert_template(cb_text)
        except Exception:
            pass

    def _detect_plain_line_table(self, lines, start_idx):
        """Detects plain text comparison tables (e.g. Buyer \\n Seller \\n Asset... or Point \\n Business \\n Trading).
        Returns (headers, data_rows, consumed_count) or (None, None, 0).
        """
        import re
        candidates = []
        i = start_idx
        while i < len(lines):
            line = lines[i].strip()
            if not line:
                break
            if line.startswith('#') or line.startswith('```') or line.startswith('•') or line.startswith('- ') or line.startswith('* '):
                break
            if any(c in line for c in ['↓', '↑', '→', '│', '┌', '└', '├', '─', '┬', '┤', '┴', '┼', '+', '=']):
                break
            if line.endswith(':') or line.endswith('।') or line.endswith('.'):
                break
            if re.match(r'^\d+\.\s*', line):
                break
            if line.startswith('|') and line.endswith('|'):
                break
            if '\t' in lines[i]:
                break
            candidates.append(line)
            i += 1

        n = len(candidates)
        if n < 4:
            return None, None, 0

        # Try 3-column table
        if n >= 6 and n % 3 == 0:
            h1, h2, h3 = candidates[0], candidates[1], candidates[2]
            is_point = any(k in h1.lower() for k in ['point', 'basis', 'आधार', 'feature', 'aspect'])
            all_short = len(h1) < 20 and len(h2) < 20 and len(h3) < 20
            if is_point or all_short:
                rows = []
                for k in range(3, n, 3):
                    rows.append([candidates[k], candidates[k+1], candidates[k+2]])
                return [h1, h2, h3], rows, n

        # Try 2-column table
        if n >= 4 and n % 2 == 0:
            h1, h2 = candidates[0], candidates[1]
            if len(h1) < 25 and len(h2) < 25:
                rows = []
                for k in range(2, n, 2):
                    rows.append([candidates[k], candidates[k+1]])
                return [h1, h2], rows, n

        return None, None, 0

    def auto_format_text(self):
        """Cleans and standardizes pasted or existing text into book textbook format.
        Preserves code blocks and inner box structures untouched.
        Automatically converts plain line tables (Buyer/Seller, Broker/Bank) into Markdown tables.
        """
        raw = self.get_content().strip()
        if not raw:
            return

        import re
        lines = raw.split("\n")
        cleaned_lines = []
        in_code = False
        l_idx = 0

        while l_idx < len(lines):
            line = lines[l_idx]
            stripped = line.strip()

            if stripped.startswith("```"):
                in_code = not in_code
                cleaned_lines.append(stripped)
                l_idx += 1
                continue

            if in_code:
                # Inside code block: preserve exact text, spaces, and formatting
                cleaned_lines.append(line)
                l_idx += 1
                continue

            # Detect plain line tables (e.g. Buyer \n Seller \n Asset... or Broker \n Bank \n ...)
            h, r, consumed = self._detect_plain_line_table(lines, l_idx)
            if h and r and consumed > 0:
                hdr_str = "| " + " | ".join(h) + " |"
                sep_str = "| " + " | ".join(["---"] * len(h)) + " |"
                if cleaned_lines and cleaned_lines[-1] != "":
                    cleaned_lines.append("")
                cleaned_lines.append(hdr_str)
                cleaned_lines.append(sep_str)
                for row_data in r:
                    cleaned_lines.append("| " + " | ".join(row_data) + " |")
                cleaned_lines.append("")
                l_idx += consumed
                continue

            # If line is part of a markdown or tab-separated table, preserve it intact
            is_pipe_table = stripped.startswith("|") and stripped.endswith("|") and stripped.count("|") >= 2
            is_tab_table = '\t' in line and not stripped.startswith("#") and not stripped.startswith("•")
            if is_pipe_table or is_tab_table:
                cleaned_lines.append(stripped if is_pipe_table else line)
                l_idx += 1
                continue

            if not stripped:
                if cleaned_lines and cleaned_lines[-1] != "":
                    cleaned_lines.append("")
                l_idx += 1
                continue

            # Standardize bullet symbols
            if stripped.startswith("- ") or stripped.startswith("* "):
                stripped = "• " + stripped[2:].strip()

            # Ensure separation before numbered sections or headings
            is_num_heading = bool(re.match(r'^\d+\.\s+', stripped))
            is_hash_heading = stripped.startswith("#")
            is_section_label = any(stripped.startswith(k) for k in [
                "Concept:", "Definition:", "Simple Explanation:", "How It Works:",
                "Example:", "Important Points:", "Key Takeaway:", "Key Takeaways:",
                "सरल शब्दों में:", "महत्वपूर्ण नियम:"
            ]) or (any(stripped == k for k in ["Concept", "Definition", "Key Takeaways"]) and len(stripped) < 20)

            if (is_num_heading or is_hash_heading or is_section_label) and cleaned_lines and cleaned_lines[-1] != "":
                cleaned_lines.append("")

            cleaned_lines.append(stripped)
            l_idx += 1

        formatted_result = "\n".join(cleaned_lines)
        self.set_content(formatted_result)
        if self.on_change_cb:
            self.on_change_cb()


