# ============================================================
# OEM NUMBER SPLITTER v2
# Clean UI, theme switcher, better typography
# Always-on-top floating window for eBay listing
# ============================================================

import tkinter as tk
from tkinter import font as tkfont
import pyperclip

CHAR_LIMIT = 65

# ============================================================
# THEMES
# ============================================================
THEMES = {
    "Dark Blue": {
        "bg":         "#0f1923",
        "bg2":        "#1a2634",
        "bg3":        "#243447",
        "accent":     "#2196f3",
        "accent2":    "#1565c0",
        "text":       "#e8f0fe",
        "text2":      "#90a4ae",
        "green":      "#00e676",
        "border":     "#2196f3",
        "chunk_bg":   "#1a2634",
        "chunk_sel":  "#1565c0",
        "badge":      "#2196f3",
        "badge_done": "#00c853",
    },
    "Midnight": {
        "bg":         "#111111",
        "bg2":        "#1c1c1c",
        "bg3":        "#272727",
        "accent":     "#bb86fc",
        "accent2":    "#7b1fa2",
        "text":       "#ffffff",
        "text2":      "#888888",
        "green":      "#03dac6",
        "border":     "#bb86fc",
        "chunk_bg":   "#1c1c1c",
        "chunk_sel":  "#37003c",
        "badge":      "#bb86fc",
        "badge_done": "#03dac6",
    },
    "Ocean": {
        "bg":         "#0d2137",
        "bg2":        "#0d3251",
        "bg3":        "#0d4a70",
        "accent":     "#00b4d8",
        "accent2":    "#0077b6",
        "text":       "#caf0f8",
        "text2":      "#90e0ef",
        "green":      "#80ffdb",
        "border":     "#00b4d8",
        "chunk_bg":   "#0d3251",
        "chunk_sel":  "#023e8a",
        "badge":      "#00b4d8",
        "badge_done": "#80ffdb",
    },
    "Light": {
        "bg":         "#f5f5f5",
        "bg2":        "#ffffff",
        "bg3":        "#e8e8e8",
        "accent":     "#1976d2",
        "accent2":    "#0d47a1",
        "text":       "#212121",
        "text2":      "#757575",
        "green":      "#2e7d32",
        "border":     "#1976d2",
        "chunk_bg":   "#ffffff",
        "chunk_sel":  "#e3f2fd",
        "badge":      "#1976d2",
        "badge_done": "#2e7d32",
    },
    "Sunset": {
        "bg":         "#1a0a00",
        "bg2":        "#2d1200",
        "bg3":        "#3d1f00",
        "accent":     "#ff6d00",
        "accent2":    "#e65100",
        "text":       "#fff3e0",
        "text2":      "#ffcc80",
        "green":      "#ffd600",
        "border":     "#ff6d00",
        "chunk_bg":   "#2d1200",
        "chunk_sel":  "#bf360c",
        "badge":      "#ff6d00",
        "badge_done": "#ffd600",
    },
}

# ============================================================
# SPLIT LOGIC
# ============================================================
def split_oems(text, limit):
    parts = [p.strip() for p in text.split(",") if p.strip()]
    chunks = []
    current = ""
    for part in parts:
        candidate = current + ", " + part if current else part
        if len(candidate) <= limit:
            current = candidate
        else:
            if current:
                chunks.append(current)
            current = part
    if current:
        chunks.append(current)
    return chunks

# ============================================================
# APP
# ============================================================
class OEMSplitter:
    def __init__(self, root):
        self.root        = root
        self.root.title("OEM Splitter")
        self.root.attributes("-topmost", True)
        self.root.resizable(False, False)
        self.root.geometry("360x580")

        self.chunks      = []
        self.current_idx = 0
        self.limit_var   = tk.IntVar(value=CHAR_LIMIT)
        self.theme_var   = tk.StringVar(value="Dark Blue")
        self.T           = THEMES["Dark Blue"]

        self._build()
        self._apply_theme()

    # ── BUILD ────────────────────────────────────────────────
    def _build(self):
        # HEADER
        self.header = tk.Frame(self.root, pady=10)
        self.header.pack(fill=tk.X)

        self.title_lbl = tk.Label(
            self.header, text="TEXT Splitter⭐",
            font=("Segoe UI", 15, "bold"))
        self.title_lbl.pack()

        self.sub_lbl = tk.Label(
            self.header, text="for eBay listings",
            font=("Segoe UI", 8))
        self.sub_lbl.pack()

        # THEME ROW
        self.theme_row = tk.Frame(self.root, pady=4)
        self.theme_row.pack(fill=tk.X, padx=14)

        self.theme_lbl = tk.Label(
            self.theme_row, text="Theme:",
            font=("Segoe UI", 8))
        self.theme_lbl.pack(side=tk.LEFT)

        self.theme_menu = tk.OptionMenu(
            self.theme_row, self.theme_var,
            *THEMES.keys(), command=self._on_theme_change)
        self.theme_menu.config(
            font=("Segoe UI", 8), relief="flat",
            bd=0, highlightthickness=0, width=10)
        self.theme_menu.pack(side=tk.LEFT, padx=6)

        # LIMIT ROW
        self.limit_row = tk.Frame(self.root, pady=2)
        self.limit_row.pack(fill=tk.X, padx=14)

        self.limit_lbl = tk.Label(
            self.limit_row, text="Char limit:",
            font=("Segoe UI", 8))
        self.limit_lbl.pack(side=tk.LEFT)

        self.limit_entry = tk.Entry(
            self.limit_row, textvariable=self.limit_var,
            width=5, font=("Segoe UI", 8),
            relief="flat", bd=4)
        self.limit_entry.pack(side=tk.LEFT, padx=6)

        self.apply_btn = tk.Button(
            self.limit_row, text="Apply",
            font=("Segoe UI", 8),
            relief="flat", bd=0, padx=8, pady=2,
            cursor="hand2",
            command=self.process)
        self.apply_btn.pack(side=tk.LEFT)

        # DIVIDER
        self.div1 = tk.Frame(self.root, height=1)
        self.div1.pack(fill=tk.X, padx=14, pady=6)

        # INPUT LABEL
        self.input_lbl = tk.Label(
            self.root, text="Paste your OEM numbers here bbg:",
            font=("Segoe UI", 9, "bold"), anchor="w")
        self.input_lbl.pack(fill=tk.X, padx=14)

        # INPUT BOX
        self.input_frame = tk.Frame(
            self.root, bd=1, relief="flat",
            highlightthickness=1)
        self.input_frame.pack(fill=tk.X, padx=14, pady=4)

        self.input_text = tk.Text(
            self.input_frame, height=4,
            font=("Segoe UI", 9),
            relief="flat", bd=6,
            wrap=tk.WORD)
        self.input_text.pack(fill=tk.X)
        self.input_text.bind("<KeyRelease>", lambda e: self.process())

        # BUTTONS
        self.btn_row = tk.Frame(self.root)
        self.btn_row.pack(fill=tk.X, padx=14, pady=6)

        self.paste_btn = tk.Button(
            self.btn_row, text="SPLIT",
            font=("Segoe UI", 9, "bold"),
            relief="flat", bd=0,
            pady=7, cursor="hand2",
            command=self.paste_and_split)
        self.paste_btn.pack(side=tk.LEFT, fill=tk.X,
                             expand=True, padx=(0, 4))

        self.clear_btn = tk.Button(
            self.btn_row, text="✕  Clear",
            font=("Segoe UI", 9),
            relief="flat", bd=0,
            pady=7, cursor="hand2",
            command=self.clear)
        self.clear_btn.pack(side=tk.LEFT, padx=(4, 0))

        # STATUS
        self.status_var = tk.StringVar(value="AREEB THE GOAT")
        self.status_lbl = tk.Label(
            self.root, textvariable=self.status_var,
            font=("Segoe UI", 8), anchor="w")
        self.status_lbl.pack(fill=tk.X, padx=14, pady=2)

        # DIVIDER
        self.div2 = tk.Frame(self.root, height=1)
        self.div2.pack(fill=tk.X, padx=14, pady=4)

        # CHUNKS LABEL
        self.chunks_lbl = tk.Label(
            self.root, text="OEMS — copy one by one into eBay:",
            font=("Segoe UI", 9, "bold"), anchor="w")
        self.chunks_lbl.pack(fill=tk.X, padx=14)

        # CHUNKS SCROLL AREA
        self.scroll_outer = tk.Frame(self.root)
        self.scroll_outer.pack(fill=tk.BOTH, expand=True,
                                padx=14, pady=4)

        self.ch_canvas = tk.Canvas(
            self.scroll_outer, highlightthickness=0)
        self.ch_scroll = tk.Scrollbar(
            self.scroll_outer, orient="vertical",
            command=self.ch_canvas.yview)
        self.ch_canvas.configure(yscrollcommand=self.ch_scroll.set)
        self.ch_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.ch_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.ch_inner = tk.Frame(self.ch_canvas)
        self.ch_canvas.create_window(
            (0, 0), window=self.ch_inner, anchor="nw")
        self.ch_inner.bind("<Configure>", lambda e:
            self.ch_canvas.configure(
                scrollregion=self.ch_canvas.bbox("all")))

        # NAV BAR
        self.nav = tk.Frame(self.root, pady=8)
        self.nav.pack(fill=tk.X, side=tk.BOTTOM)

        self.prev_btn = tk.Button(
            self.nav, text="◀  Prev",
            font=("Segoe UI", 9),
            relief="flat", bd=0,
            padx=16, pady=6,
            cursor="hand2",
            command=self.prev_chunk)
        self.prev_btn.pack(side=tk.LEFT, padx=8, fill=tk.X, expand=True)

        self.nav_lbl = tk.Label(
            self.nav, text="— / —",
            font=("Segoe UI", 10, "bold"))
        self.nav_lbl.pack(side=tk.LEFT, expand=True)

        self.next_btn = tk.Button(
            self.nav, text="Next  ▶",
            font=("Segoe UI", 9, "bold"),
            relief="flat", bd=0,
            padx=16, pady=6,
            cursor="hand2",
            command=self.next_chunk)
        self.next_btn.pack(side=tk.LEFT, padx=8, fill=tk.X, expand=True)

    # ── THEME ────────────────────────────────────────────────
    def _on_theme_change(self, _=None):
        self.T = THEMES[self.theme_var.get()]
        self._apply_theme()
        self._render_chunks()

    def _apply_theme(self):
        T = self.T
        self.root.configure(bg=T["bg"])

        # Header
        self.header.configure(bg=T["accent"])
        self.title_lbl.configure(bg=T["accent"], fg=T["text"])
        self.sub_lbl.configure(bg=T["accent"], fg=T["text2"])

        # Theme row
        self.theme_row.configure(bg=T["bg"])
        self.theme_lbl.configure(bg=T["bg"], fg=T["text2"])
        self.theme_menu.configure(
            bg=T["bg2"], fg=T["text"],
            activebackground=T["accent"],
            activeforeground=T["text"])
        self.theme_menu["menu"].configure(
            bg=T["bg2"], fg=T["text"],
            activebackground=T["accent"],
            activeforeground=T["text"])

        # Limit row
        self.limit_row.configure(bg=T["bg"])
        self.limit_lbl.configure(bg=T["bg"], fg=T["text2"])
        self.limit_entry.configure(
            bg=T["bg2"], fg=T["text"],
            insertbackground=T["text"])
        self.apply_btn.configure(
            bg=T["bg3"], fg=T["text"],
            activebackground=T["accent"],
            activeforeground=T["text"])

        # Dividers
        self.div1.configure(bg=T["bg3"])
        self.div2.configure(bg=T["bg3"])

        # Input
        self.input_lbl.configure(bg=T["bg"], fg=T["text"])
        self.input_frame.configure(
            bg=T["border"],
            highlightbackground=T["border"])
        self.input_text.configure(
            bg=T["bg2"], fg=T["text"],
            insertbackground=T["text"])

        # Buttons
        self.paste_btn.configure(
            bg=T["accent"], fg=T["text"],
            activebackground=T["accent2"],
            activeforeground=T["text"])
        self.clear_btn.configure(
            bg=T["bg3"], fg=T["text2"],
            activebackground=T["bg2"],
            activeforeground=T["text"])
        self.btn_row.configure(bg=T["bg"])

        # Status
        self.status_lbl.configure(bg=T["bg"], fg=T["text2"])

        # Labels
        self.chunks_lbl.configure(bg=T["bg"], fg=T["text"])

        # Scroll area
        self.scroll_outer.configure(bg=T["bg"])
        self.ch_canvas.configure(bg=T["bg"])
        self.ch_inner.configure(bg=T["bg"])
        self.ch_scroll.configure(
            bg=T["bg2"], troughcolor=T["bg3"])

        # Nav
        self.nav.configure(bg=T["bg2"])
        self.nav_lbl.configure(bg=T["bg2"], fg=T["text"])
        self.prev_btn.configure(
            bg=T["bg3"], fg=T["text"],
            activebackground=T["accent"],
            activeforeground=T["text"])
        self.next_btn.configure(
            bg=T["accent"], fg=T["text"],
            activebackground=T["accent2"],
            activeforeground=T["text"])

    # ── LOGIC ────────────────────────────────────────────────
    def paste_and_split(self):
        try:
            text = self.root.clipboard_get()
            self.input_text.delete("1.0", tk.END)
            self.input_text.insert("1.0", text)
            self.process()
        except Exception:
            self.status_var.set("⚠ Nothing found in clipboard")

    def process(self):
        raw = self.input_text.get("1.0", tk.END).strip()
        if not raw:
            self.chunks = []
            self.current_idx = 0
            self._render_chunks()
            self.status_var.set("Paste OEM numbers above ↑")
            return
        limit        = self.limit_var.get()
        self.chunks  = split_oems(raw, limit)
        self.current_idx = 0
        self._render_chunks()
        oem_cnt = len([p for p in raw.split(",") if p.strip()])
        n       = len(self.chunks)
        self.status_var.set(
            f"{oem_cnt} OEM numbers  →  {n} chunk{'s' if n!=1 else ''}")
        if self.chunks:
            self._copy_chunk(0)

    def _render_chunks(self):
        T = self.T
        for w in self.ch_inner.winfo_children():
            w.destroy()

        for i, chunk in enumerate(self.chunks):
            is_sel = (i == self.current_idx)
            bg     = T["chunk_sel"] if is_sel else T["chunk_bg"]
            bdcol  = T["accent"] if is_sel else T["bg3"]

            row = tk.Frame(
                self.ch_inner, bg=bg,
                highlightbackground=bdcol,
                highlightthickness=1,
                pady=5, padx=8)
            row.pack(fill=tk.X, pady=3)

            # Left: badge + number
            left = tk.Frame(row, bg=bg)
            left.pack(side=tk.LEFT, padx=(0,8))

            badge_bg = T["badge_done"] if is_sel else T["badge"]
            tk.Label(left,
                     text=f" {i+1} ",
                     bg=badge_bg,
                     fg="#000000" if T == THEMES["Light"] else "#ffffff",
                     font=("Segoe UI", 8, "bold"),
                     padx=4, pady=2).pack()

            # Middle: chunk text
            tk.Label(row,
                     text=chunk,
                     bg=bg, fg=T["text"],
                     font=("Segoe UI", 9),
                     wraplength=190,
                     justify="left",
                     anchor="w").pack(side=tk.LEFT,
                                      fill=tk.X, expand=True)

            # Right: char count + copy btn
            right = tk.Frame(row, bg=bg)
            right.pack(side=tk.RIGHT)

            tk.Label(right,
                     text=f"{len(chunk)}c",
                     bg=bg, fg=T["text2"],
                     font=("Segoe UI", 7)).pack(anchor="e")

            idx = i
            tk.Button(right,
                      text="Copy",
                      font=("Segoe UI", 7, "bold"),
                      bg=T["accent"], fg=T["text"],
                      relief="flat", bd=0,
                      padx=6, pady=2,
                      cursor="hand2",
                      activebackground=T["accent2"],
                      activeforeground=T["text"],
                      command=lambda x=idx: self._copy_chunk(x)
                      ).pack(anchor="e", pady=2)

        self.ch_canvas.configure(
            scrollregion=self.ch_canvas.bbox("all"))
        self._update_nav()

    def _copy_chunk(self, idx):
        if not self.chunks or idx >= len(self.chunks):
            return
        self.current_idx = idx
        text = self.chunks[idx]
        try:
            pyperclip.copy(text)
        except Exception:
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
        self._render_chunks()
        self.status_var.set(
            f"✅  Chunk {idx+1} of {len(self.chunks)} copied  "
            f"({len(text)} chars) — paste into eBay now")

    def next_chunk(self):
        if not self.chunks:
            return
        if self.current_idx < len(self.chunks) - 1:
            self._copy_chunk(self.current_idx + 1)
        else:
            self.status_var.set("✅  All chunks done!")

    def prev_chunk(self):
        if not self.chunks:
            return
        if self.current_idx > 0:
            self._copy_chunk(self.current_idx - 1)

    def _update_nav(self):
        if self.chunks:
            self.nav_lbl.config(
                text=f"{self.current_idx + 1}  /  {len(self.chunks)}")
        else:
            self.nav_lbl.config(text="— / —")

    def clear(self):
        self.input_text.delete("1.0", tk.END)
        self.chunks      = []
        self.current_idx = 0
        self._render_chunks()
        self.status_var.set("Paste OEM numbers above ↑")


# ── RUN ─────────────────────────────────────────────────────
root = tk.Tk()
app  = OEMSplitter(root)
root.mainloop()
