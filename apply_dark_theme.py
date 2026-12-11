"""Apply the futuristic dark UI theme to the existing Tkinter app."""
from pathlib import Path
import re

path = Path("Download_Manager.py")
src = path.read_text(encoding="utf-8")

# Replace the app's single shared palette. Every widget already uses these
# constants, so the base surfaces remain consistent across the interface.
palette = {
    'BG = "#f0f3f8"': 'BG = "#0b1220"',
    'TOOL_BG = "#dce6f5"': 'TOOL_BG = "#111d31"',
    'BORDER = "#9fb3d1"': 'BORDER = "#263a56"',
    'SEL = "#316ac5"': 'SEL = "#1768d2"',
    'BLUE = "#2f6fd0"': 'BLUE = "#39bdf8"',
    'GREEN = "#3aa04a"': 'GREEN = "#22c55e"',
}
for old, new in palette.items():
    if old not in src:
        raise SystemExit(f"Missing expected palette line: {old}")
    src = src.replace(old, new, 1)

# Rebuild ttk styling so tables, tabs, labels, entries, checkboxes and
# dropdowns all share a readable dark color system.
start = src.index("    def _build_style(self):")
end = src.index("    def _build_menu(self):", start)
style_method = '''    def _build_style(self):
        st = ttk.Style(self)
        st.theme_use("clam")

        bg = BG
        panel = "#101b2d"
        raised = "#17263d"
        border = "#2a405e"
        text = "#e5eefb"
        muted = "#9aafc9"
        accent = BLUE

        st.configure(".", background=bg, foreground=text, font=("Segoe UI", 9))
        st.configure("TFrame", background=bg)
        st.configure("TLabel", background=bg, foreground=text)
        st.configure("TLabelframe", background=bg, foreground=accent, bordercolor=border)
        st.configure("TLabelframe.Label", background=bg, foreground=accent, font=("Segoe UI", 9, "bold"))

        st.configure("TButton", background=raised, foreground=text, bordercolor=border,
                     lightcolor=raised, darkcolor=bg, padding=(11, 6), font=("Segoe UI", 9, "bold"), relief="flat")
        st.map("TButton",
               background=[("disabled", "#152236"), ("pressed", "#124f86"), ("active", "#203b5b")],
               foreground=[("disabled", "#657a96"), ("active", "#f4f9ff")])

        st.configure("TEntry", fieldbackground=panel, foreground=text, insertcolor=text,
                     bordercolor=border, lightcolor=border, darkcolor=bg, padding=(7, 6))
        st.map("TEntry", fieldbackground=[("disabled", "#111a29")],
               foreground=[("disabled", "#71839c")])

        st.configure("TCombobox", fieldbackground=panel, background=raised, foreground=text,
                     arrowcolor=accent, bordercolor=border, lightcolor=border, darkcolor=bg, padding=(7, 5))
        st.map("TCombobox",
               fieldbackground=[("readonly", panel), ("disabled", "#111a29")],
               foreground=[("readonly", text), ("disabled", "#71839c")],
               selectbackground=[("readonly", SEL)], selectforeground=[("readonly", "#ffffff")],
               background=[("active", "#203b5b")])

        st.configure("TCheckbutton", background=bg, foreground="#c8d7eb", padding=(3, 4))
        st.map("TCheckbutton", background=[("active", bg)],
               foreground=[("active", "#7dd3fc"), ("disabled", "#657a96")])

        st.configure("TNotebook", background=bg, borderwidth=0, tabmargins=(2, 4, 2, 0))
        st.configure("TNotebook.Tab", background=raised, foreground=muted,
                     padding=(15, 7), font=("Segoe UI", 9, "bold"), borderwidth=0)
        st.map("TNotebook.Tab",
               background=[("selected", "#203754"), ("active", "#1b304c")],
               foreground=[("selected", "#7dd3fc"), ("active", text)])

        st.configure("TPanedwindow", background=bg)
        st.configure("Treeview", background=panel, fieldbackground=panel, foreground=text,
                     rowheight=29, borderwidth=0, font=("Segoe UI", 9))
        st.map("Treeview", background=[("selected", SEL)], foreground=[("selected", "#ffffff")])
        st.configure("Treeview.Heading", background=raised, foreground="#b7c9df",
                     relief="flat", font=("Segoe UI", 9, "bold"), padding=(9, 8))
        st.map("Treeview.Heading", background=[("active", "#254363")],
               foreground=[("active", "#ecf7ff")])

        st.configure("TScrollbar", background=raised, troughcolor=panel,
                     arrowcolor=muted, bordercolor=panel, lightcolor=raised, darkcolor=panel)
        st.map("TScrollbar", background=[("active", "#2b496e")])
        st.configure("Horizontal.TProgressbar", background=accent, troughcolor=panel,
                     bordercolor=panel, lightcolor=accent, darkcolor=accent)
'''
src = src[:start] + style_method + src[end:]

# Give the menu and its submenus the same dark treatment.
src = src.replace('m = tk.Menu(self)', 'm = tk.Menu(self, bg="#111d31", fg="#e5eefb", activebackground=SEL, activeforeground="#ffffff", bd=0, relief="flat")', 1)
src = src.replace('f = tk.Menu(m, tearoff=0)', 'f = tk.Menu(m, tearoff=0, bg="#111d31", fg="#e5eefb", activebackground=SEL, activeforeground="#ffffff", bd=0)', 1)
src = src.replace('d = tk.Menu(m, tearoff=0)', 'd = tk.Menu(m, tearoff=0, bg="#111d31", fg="#e5eefb", activebackground=SEL, activeforeground="#ffffff", bd=0)', 1)
src = src.replace('h = tk.Menu(m, tearoff=0)', 'h = tk.Menu(m, tearoff=0, bg="#111d31", fg="#e5eefb", activebackground=SEL, activeforeground="#ffffff", bd=0)', 1)

# Brighter, more cohesive toolbar accent colors.
src = src.replace('self._start, "#2a9d3c"', 'self._start, "#22c55e"', 1)
src = src.replace('self._stop, "#c0392b"', 'self._stop, "#fb7185"', 1)
src = src.replace('self._remove_completed, "#7a5c00"', 'self._remove_completed, "#f59e0b"', 1)
src = src.replace('lambda: open_path(self._ensure_out()), "#b8860b"', 'lambda: open_path(self._ensure_out()), "#fbbf24"', 1)
src = src.replace('self._update, "#555"', 'self._update, "#a78bfa"', 1)

# Toolbar button hover, disabled text and icon labels.
src = src.replace('bg = "#fdfeff" if on else TOOL_BG', 'bg = "#1d3452" if on else TOOL_BG', 1)
src = src.replace('highlightbackground="#7a96c2" if on else TOOL_BG', 'highlightbackground="#39bdf8" if on else TOOL_BG', 1)
src = src.replace('fg="#1b2a41" if flag else "#a7b0bd"', 'fg="#e5eefb" if flag else "#6b7e98"', 1)
src = src.replace('else "#a7b0bd"', 'else "#6b7e98"', 1)

# Native widgets that do not inherit ttk styles.
src = src.replace('bg="white", font=("Segoe UI", 10), activestyle="none",',
                  'bg="#101b2d", fg="#dce8f7", font=("Segoe UI", 10), activestyle="none",', 1)
src = src.replace('fg="#1b2a41"', 'fg="#dce8f7"')
src = src.replace('fg="#555"', 'fg="#9aafc9"')
src = src.replace('bg="white", highlightthickness=1', 'bg="#0f1a2b", highlightthickness=1')
src = src.replace('font=("Consolas", 9), bg="white")',
                  'font=("Consolas", 9), bg="#0f1a2b", fg="#c8d7eb", insertbackground="#e5eefb", selectbackground=SEL, selectforeground="#ffffff")', 1)
src = src.replace('bg="#e4e8ef"', 'bg="#101b2d"')
src = src.replace('tk.Frame(self, bg="#101b2d", bd=1, relief="sunken")',
                  'tk.Frame(self, bg="#101b2d", bd=0, relief="flat")')
# Give both status labels explicit high-contrast text.
src = src.replace('tk.Label(s, textvariable=self.sb_msg, bg="#101b2d", anchor="w", padx=8)',
                  'tk.Label(s, textvariable=self.sb_msg, bg="#101b2d", fg="#b8cbe2", anchor="w", padx=10, pady=4)')
src = src.replace('tk.Label(s, textvariable=self.sb_cnt, bg="#101b2d", anchor="e", padx=8)',
                  'tk.Label(s, textvariable=self.sb_cnt, bg="#101b2d", fg="#7dd3fc", anchor="e", padx=10, pady=4)')

# Use dark canvas surfaces and brighter graph/progress colors.
src = src.replace('tk.Canvas(R, width=300, height=92, bg="white", highlightthickness=1,',
                  'tk.Canvas(R, width=300, height=92, bg="#0f1a2b", highlightthickness=1,', 1)
src = src.replace('highlightbackground=BORDER)', 'highlightbackground=BORDER)', 1)

# Recolor row state tags for dark backgrounds.
src = src.replace('(("done", "#1c7c2c"), ("error", "#c0392b"), ("active", "#1f5fbf"),\n                         ("queued", "#222222"), ("stopped", "#888888"))',
                  '(("done", "#4ade80"), ("error", "#fb7185"), ("active", "#60a5fa"),\n                         ("queued", "#d5e2f3"), ("stopped", "#8294ad"))', 1)

# Avoid any remaining pure-white Tk surfaces in this UI source.
src = src.replace('bg="white"', 'bg="#101b2d"')
src = src.replace('background="white"', 'background="#101b2d"')

# Ensure the settings panel and outer frames inherit the dark palette.
src = src.replace('self.configure(bg=BG)', 'self.configure(bg=BG)', 1)

if 'background="#101b2d"' not in src and 'bg="#101b2d"' not in src:
    raise SystemExit("Dark surface styles did not apply")
if 'background=[("selected", SEL)]' not in src:
    raise SystemExit("Dark tree styles did not apply")
if 'def _build_style(self):' not in src:
    raise SystemExit("Theme method not present")

path.write_text(src, encoding="utf-8", newline="")
print("Applied futuristic dark theme: midnight navy surfaces, cyan highlights, dark queue/log panels, styled controls and menus.")
