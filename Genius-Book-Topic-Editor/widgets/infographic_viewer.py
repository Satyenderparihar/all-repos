"""
infographic_viewer.py - Infographic preview, selection, replacement, and auto-fitting controls.
Strictly respects proportional scaling, aspect ratio, and the existing 6.12" x 9.0" box limit.
"""

import os
import tkinter as tk
from tkinter import ttk, filedialog
from PIL import Image, ImageTk
import theme


class InfographicViewerWidget(tk.Frame):
    def __init__(self, parent, on_image_change_cb=None):
        super().__init__(parent, bg=theme.BG_PANEL, bd=1, relief="solid", highlightbackground=theme.BORDER)
        self.on_image_change_cb = on_image_change_cb
        
        self.current_pil_img = None
        self.current_info = None
        self.new_image_path = None
        self.remove_requested = False
        self._tk_photo = None  # Prevent GC

        self._build_ui()

    def _build_ui(self):
        # Header
        hdr_frame = tk.Frame(self, bg=theme.BG_PANEL)
        hdr_frame.pack(fill="x", padx=12, pady=(10, 4))

        lbl_title = tk.Label(
            hdr_frame,
            text="🖼 TOPIC INFOGRAPHIC BOX",
            font=theme.FONT_SUBTITLE,
            fg=theme.GOLD,
            bg=theme.BG_PANEL
        )
        lbl_title.pack(side="left")

        self.lbl_status = tk.Label(
            hdr_frame,
            text="○ Infographic Pending",
            font=theme.FONT_SMALL,
            fg=theme.RED,
            bg=theme.BG_PANEL
        )
        self.lbl_status.pack(side="right")

        # Rules notice banner
        notice = tk.Label(
            self,
            text="Auto-fits inside existing 6.12″ width box • Aspect ratio preserved • No stretching",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_MUTED,
            bg=theme.BG_PANEL
        )
        notice.pack(anchor="w", padx=12, pady=(0, 6))

        # Preview Container
        self.preview_container = tk.Frame(self, bg=theme.BG_INPUT, bd=1, relief="solid", highlightbackground=theme.BORDER, height=220)
        self.preview_container.pack(fill="both", expand=True, padx=12, pady=(0, 8))
        self.preview_container.pack_propagate(False)

        self.lbl_preview = tk.Label(self.preview_container, bg=theme.BG_INPUT, fg=theme.TEXT_MUTED, text="No Image Loaded")
        self.lbl_preview.pack(fill="both", expand=True, padx=4, pady=4)

        # Image Info Label
        self.lbl_meta = tk.Label(
            self,
            text="Dimensions: N/A | File size: N/A",
            font=theme.FONT_SMALL,
            fg=theme.TEXT_MUTED,
            bg=theme.BG_PANEL
        )
        self.lbl_meta.pack(anchor="w", padx=12, pady=(0, 6))

        # Action Buttons
        btn_frame = tk.Frame(self, bg=theme.BG_PANEL)
        btn_frame.pack(fill="x", padx=12, pady=(0, 10))

        self.btn_select = tk.Button(
            btn_frame,
            text="📁 Select Image",
            font=theme.FONT_BODY_BOLD,
            bg=theme.GOLD,
            fg=theme.BG_DARK,
            bd=0,
            padx=12,
            pady=4,
            cursor="hand2",
            command=self.select_image_file
        )
        self.btn_select.pack(side="left", padx=(0, 6))

        self.btn_replace = tk.Button(
            btn_frame,
            text="🔄 Replace Image",
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.TEXT_PRIMARY,
            bd=0,
            padx=10,
            pady=4,
            cursor="hand2",
            command=self.select_image_file
        )
        self.btn_replace.pack(side="left", padx=4)

        self.btn_remove = tk.Button(
            btn_frame,
            text="🗑 Remove",
            font=theme.FONT_BODY,
            bg=theme.BG_INPUT,
            fg=theme.RED,
            bd=0,
            padx=8,
            pady=4,
            cursor="hand2",
            command=self.remove_image
        )
        self.btn_remove.pack(side="right")

    def set_image(self, pil_img, info_dict):
        """Displays existing topic image."""
        self.current_pil_img = pil_img
        self.current_info = info_dict
        self.new_image_path = None
        self.remove_requested = False

        if pil_img:
            self._render_pil_preview(pil_img)
            self.lbl_status.config(text="✓ Infographic Added", fg=theme.GREEN)
            w = info_dict.get('width', '?')
            h = info_dict.get('height', '?')
            kb = info_dict.get('size_kb', '?')
            self.lbl_meta.config(text=f"Resolution: {w} × {h} px | Aspect: {round(w/h, 2) if h and h > 0 else '?'} | Size: ~{kb} KB")
            self.btn_select.pack_forget()
            self.btn_replace.pack(side="left", padx=4)
            self.btn_remove.pack(side="right")
        else:
            self._render_empty_placeholder()
            self.lbl_status.config(text="○ Infographic Pending", fg=theme.RED)
            self.lbl_meta.config(text="Dimensions: N/A | Existing: Empty Placeholder")
            self.btn_replace.pack_forget()
            self.btn_remove.pack_forget()
            self.btn_select.pack(side="left", padx=(0, 6))

    def _render_pil_preview(self, pil_img):
        # Scale proportionally to fit inside preview container (max width 280, max height 200)
        max_w, max_h = 280, 200
        w, h = pil_img.size
        scale = min(max_w / w, max_h / h)
        new_w, new_h = max(1, int(w * scale)), max(1, int(h * scale))

        thumb = pil_img.copy().resize((new_w, new_h), Image.Resampling.LANCZOS)
        self._tk_photo = ImageTk.PhotoImage(thumb)
        self.lbl_preview.config(image=self._tk_photo, text="")

    def _render_empty_placeholder(self):
        self._tk_photo = None
        self.lbl_preview.config(
            image="",
            text="[INFOGRAPHIC BOX — EMPTY]\nClick 'Select Image' to choose an infographic"
        )

    def select_image_file(self):
        path = filedialog.askopenfilename(
            title="Select Topic Infographic Image",
            filetypes=[
                ("Image files", "*.png;*.jpg;*.jpeg;*.webp;*.bmp"),
                ("PNG Image", "*.png"),
                ("JPEG Image", "*.jpg;*.jpeg"),
                ("All files", "*.*")
            ]
        )
        if not path or not os.path.exists(path):
            return

        try:
            pil_img = Image.open(path)
            self.new_image_path = path
            self.remove_requested = False
            self._render_pil_preview(pil_img)

            w, h = pil_img.size
            kb = round(os.path.getsize(path) / 1024, 1)
            self.lbl_status.config(text="✓ New Image Selected (Unsaved)", fg=theme.YELLOW)
            self.lbl_meta.config(text=f"New: {os.path.basename(path)} ({w}×{h} px, {kb} KB)")

            self.btn_select.pack_forget()
            self.btn_replace.pack(side="left", padx=4)
            self.btn_remove.pack(side="right")

            if self.on_image_change_cb:
                self.on_image_change_cb()

        except Exception as e:
            tk.messagebox.showerror("Image Load Error", f"Could not load image:\n{e}")

    def remove_image(self):
        self.new_image_path = None
        self.remove_requested = True
        self._render_empty_placeholder()
        self.lbl_status.config(text="○ Marked for Removal", fg=theme.RED)
        self.lbl_meta.config(text="Infographic will be reset to empty placeholder on Save")
        if self.on_image_change_cb:
            self.on_image_change_cb()

    def get_new_image_path(self):
        return self.new_image_path

    def is_remove_requested(self):
        return self.remove_requested
