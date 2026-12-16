"""
topic_selector.py - Searchable, hierarchical topic navigation control.
Allows instant filtering by Topic Number (ID), Title, or Chapter.
Shows completion status icons next to each topic.
"""

import tkinter as tk
from tkinter import ttk
import theme


class TopicSelectorWidget(tk.Frame):
    def __init__(self, parent, on_topic_select_cb=None):
        super().__init__(parent, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        self.on_topic_select_cb = on_topic_select_cb
        self.topics = []
        self.filtered_topics = []
        self.current_selected_id = None
        self.filter_mode = "all"  # "all", "pending", "complete"

        self._build_ui()

    def _build_ui(self):
        # Header
        hdr_frame = tk.Frame(self, bg=theme.BG_PANEL)
        hdr_frame.pack(fill="x", padx=10, pady=(10, 5))

        lbl_title = tk.Label(
            hdr_frame,
            text="📑 SELECT TOPIC",
            font=theme.FONT_SUBTITLE,
            fg=theme.GOLD,
            bg=theme.BG_PANEL
        )
        lbl_title.pack(side="left")

        self.lbl_count = tk.Label(
            hdr_frame,
            text="(511 Topics)",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_MUTED,
            bg=theme.BG_PANEL
        )
        self.lbl_count.pack(side="right")

        # Search Bar
        search_frame = tk.Frame(self, bg=theme.BG_INPUT, bd=1, relief="solid", highlightbackground=theme.BORDER)
        search_frame.pack(fill="x", padx=10, pady=5)

        lbl_icon = tk.Label(search_frame, text=" 🔍 ", fg=theme.TEXT_MUTED, bg=theme.BG_INPUT, font=theme.FONT_SMALL)
        lbl_icon.pack(side="left")

        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", self._on_search_changed)
        self.search_entry = tk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.TEXT_PRIMARY,
            insertbackground=theme.GOLD,
            bd=0
        )
        self.search_entry.pack(side="left", fill="x", expand=True, padx=4, pady=4)

        btn_clear = tk.Button(
            search_frame,
            text="✕",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_MUTED,
            bg=theme.BG_INPUT,
            bd=0,
            cursor="hand2",
            command=lambda: self.search_var.set("")
        )
        btn_clear.pack(side="right", padx=4)

        # Quick Filter Pills
        filter_frame = tk.Frame(self, bg=theme.BG_PANEL)
        filter_frame.pack(fill="x", padx=10, pady=(2, 6))

        self.btn_all = tk.Button(
            filter_frame, text="All", font=theme.FONT_SMALL,
            bg=theme.GOLD, fg=theme.BG_DARK, bd=0, padx=6, pady=2,
            command=lambda: self.set_filter_mode("all")
        )
        self.btn_all.pack(side="left", padx=(0, 4))

        self.btn_pending = tk.Button(
            filter_frame, text="Pending", font=theme.FONT_SMALL,
            bg=theme.BG_INPUT, fg=theme.TEXT_SECONDARY, bd=0, padx=6, pady=2,
            command=lambda: self.set_filter_mode("pending")
        )
        self.btn_pending.pack(side="left", padx=4)

        self.btn_complete = tk.Button(
            filter_frame, text="Complete", font=theme.FONT_SMALL,
            bg=theme.BG_INPUT, fg=theme.TEXT_SECONDARY, bd=0, padx=6, pady=2,
            command=lambda: self.set_filter_mode("complete")
        )
        self.btn_complete.pack(side="left", padx=4)

        # Treeview for Part -> Chapter -> Topics
        tree_frame = tk.Frame(self, bg=theme.BG_PANEL)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "TopicTree.Treeview",
            background=theme.BG_INPUT,
            foreground=theme.TEXT_PRIMARY,
            fieldbackground=theme.BG_INPUT,
            font=theme.FONT_BODY,
            rowheight=26,
            borderwidth=0
        )
        style.map(
            "TopicTree.Treeview",
            background=[("selected", theme.BG_HIGHLIGHT)],
            foreground=[("selected", theme.GOLD_LIGHT)]
        )

        self.tree = ttk.Treeview(
            tree_frame,
            style="TopicTree.Treeview",
            show="tree",
            selectmode="browse"
        )
        self.tree.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.bind("<<TreeviewSelect>>", self._on_tree_select)

    def set_topics(self, topics):
        """Populates the treeview with the list of topic dicts."""
        self.topics = topics
        self.rebuild_tree()

    def set_filter_mode(self, mode):
        self.filter_mode = mode
        # Update buttons styling
        self.btn_all.configure(bg=theme.GOLD if mode == "all" else theme.BG_INPUT,
                               fg=theme.BG_DARK if mode == "all" else theme.TEXT_SECONDARY)
        self.btn_pending.configure(bg=theme.GOLD if mode == "pending" else theme.BG_INPUT,
                                   fg=theme.BG_DARK if mode == "pending" else theme.TEXT_SECONDARY)
        self.btn_complete.configure(bg=theme.GOLD if mode == "complete" else theme.BG_INPUT,
                                    fg=theme.BG_DARK if mode == "complete" else theme.TEXT_SECONDARY)
        self.rebuild_tree()

    def _on_search_changed(self, *args):
        self.rebuild_tree()

    def rebuild_tree(self):
        """Re-filters and renders the treeview items."""
        query = self.search_var.get().strip().lower()
        self.tree.delete(*self.tree.get_children())

        # Filtering logic
        matching_topics = []
        for t in self.topics:
            if self.filter_mode == "pending":
                if t["has_explanation"] and t["has_image"]:
                    continue
            elif self.filter_mode == "complete":
                if not (t["has_explanation"] and t["has_image"]):
                    continue

            if query:
                id_match = query in t["id"].lower()
                title_match = query in t["title"].lower()
                hint_match = query in t["hint"].lower()
                chap_match = query in t["chapter"].lower()
                part_match = query in t["part"].lower()
                if not (id_match or title_match or hint_match or chap_match or part_match):
                    continue

            matching_topics.append(t)

        self.lbl_count.config(text=f"({len(matching_topics)} / {len(self.topics)})")

        if query:
            # Flat search list for quick direct selection
            for t in matching_topics:
                icon = self._get_status_icon(t)
                item_id = self.tree.insert("", "end", iid=t["id"], text=f"{icon}  {t['display_name']}")
        else:
            # Structured hierarchy: Part -> Chapter -> Topics
            parts_dict = {}
            for t in matching_topics:
                p_name = t["part"]
                c_name = t["chapter"]
                parts_dict.setdefault(p_name, {}).setdefault(c_name, []).append(t)

            for p_name, chaps in parts_dict.items():
                p_id = f"part_{p_name}"
                p_node = self.tree.insert("", "end", iid=p_id, text=f"📂 {p_name}", open=True)
                for c_name, t_list in chaps.items():
                    c_id = f"chap_{c_name}"
                    c_node = self.tree.insert(p_node, "end", iid=c_id, text=f"📖 {c_name}", open=(len(parts_dict) <= 2))
                    for t in t_list:
                        icon = self._get_status_icon(t)
                        self.tree.insert(c_node, "end", iid=t["id"], text=f"{icon}  {t['display_name']}")

        # Re-select active topic if still visible
        if self.current_selected_id and self.tree.exists(self.current_selected_id):
            self.tree.selection_set(self.current_selected_id)
            self.tree.see(self.current_selected_id)

    def _get_status_icon(self, topic):
        if topic["has_explanation"] and topic["has_image"]:
            return "✓"
        elif topic["has_explanation"] or topic["has_image"]:
            return "◑"
        return "○"

    def _on_tree_select(self, event):
        sel = self.tree.selection()
        if not sel:
            return
        item_id = sel[0]
        if item_id.startswith("part_") or item_id.startswith("chap_"):
            return  # Parent folder clicked

        self.current_selected_id = item_id
        if self.on_topic_select_cb:
            self.on_topic_select_cb(item_id)

    def select_topic(self, topic_id):
        """Programmatically select a topic."""
        self.current_selected_id = topic_id
        if self.tree.exists(topic_id):
            self.tree.selection_set(topic_id)
            self.tree.see(topic_id)
            if self.on_topic_select_cb:
                self.on_topic_select_cb(topic_id)

    def select_next(self):
        if not self.topics or not self.current_selected_id:
            return
        idx = next((i for i, t in enumerate(self.topics) if t["id"] == self.current_selected_id), -1)
        if idx != -1 and idx + 1 < len(self.topics):
            self.select_topic(self.topics[idx + 1]["id"])

    def select_prev(self):
        if not self.topics or not self.current_selected_id:
            return
        idx = next((i for i, t in enumerate(self.topics) if t["id"] == self.current_selected_id), -1)
        if idx > 0:
            self.select_topic(self.topics[idx - 1]["id"])
