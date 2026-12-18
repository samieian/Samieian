"""SecurePass — frameless violet-glass desktop password studio."""
from __future__ import annotations

import math
import sys
import tkinter as tk
from tkinter import ttk

from password_generator import CHARACTER_GROUPS, MAX_LENGTH, MIN_LENGTH, generate_password

C = {
    "bg": "#0B0B1B", "sidebar": "#11102B", "panel": "#17152F",
    "panel2": "#231E42", "line": "#423568", "text": "#F6F1FF",
    "muted": "#A99DCB", "blue": "#AE86FF", "cyan": "#CA9CFF",
    "green": "#40D9A2", "amber": "#F5C16C", "red": "#FA778A",
}

def label(parent, text, size=11, color="text", bold=False, bg=None, **kwargs):
    return tk.Label(parent, text=text, fg=C.get(color, color),
                    bg=bg or parent.cget("bg"),
                    font=("Segoe UI", size, "bold" if bold else "normal"),
                    **kwargs)

def button(parent, text, command, primary=False, **kwargs):
    bg = C["blue"] if primary else C["panel2"]
    return tk.Button(parent, text=text, command=command, bg=bg,
                     fg="#071020" if primary else C["text"],
                     activebackground="#83A5FF" if primary else C["line"],
                     activeforeground="#071020" if primary else C["text"],
                     relief="flat", bd=0, cursor="hand2",
                     font=("Segoe UI", 11, "bold"), padx=18, pady=12,
                     highlightthickness=0, **kwargs)

class SecurePassApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("SecurePass 2.3  |  Password Studio")
        self.geometry("920x660")
        self.minsize(800, 620)
        self.configure(bg=C["bg"])
        self._restore_geometry = None
        self._maximized = False
        self._drag_offset = None
        # The custom window chrome is supported on Windows; other platforms
        # retain native chrome so standard window management still works.
        self._custom_chrome = sys.platform == "win32"
        if self._custom_chrome:
            self.overrideredirect(True)
            self.after(50, self._show_on_taskbar)
        self.length = tk.IntVar(value=15)
        self.options = {key: tk.BooleanVar(value=True) for key in CHARACTER_GROUPS}
        self.password = tk.StringVar()
        self.visible = False
        self.copy_after_id = None
        self.status = tk.StringVar(value="Ready. Passwords never leave this device.")
        self._layout()
        self._generate()
        self.bind("<Control-g>", lambda _event: self._generate())
        self.bind("<Control-c>", lambda _event: self._copy())

    def _layout(self):
        shell = tk.Frame(self, bg=C["bg"])
        shell.pack(fill="both", expand=True)
        if self._custom_chrome:
            self._make_titlebar(shell)

        side = tk.Frame(shell, bg=C["sidebar"], width=220)
        side.pack(side="left", fill="y")
        side.pack_propagate(False)
        label(side, "◈  SECUREPASS", 17, "text", True,
              bg=C["sidebar"]).pack(anchor="w", padx=24, pady=(38, 6))
        label(side, "PASSWORD STUDIO", 9, "cyan", True,
              bg=C["sidebar"]).pack(anchor="w", padx=26)
        tk.Frame(side, height=1, bg=C["line"]).pack(fill="x", padx=24, pady=32)
        label(side, "01   Generator", 11, "blue", True,
              bg=C["sidebar"]).pack(anchor="w", padx=26)
        label(side, "02   Local-only security", 10, "muted",
              bg=C["sidebar"]).pack(anchor="w", padx=26, pady=18)
        tk.Frame(side, bg=C["sidebar"]).pack(expand=True)
        label(side, "●  OFFLINE MODE", 10, "green", True,
              bg=C["sidebar"]).pack(anchor="w", padx=26)
        label(side, "No login  ·  No tracking", 9, "muted",
              bg=C["sidebar"]).pack(anchor="w", padx=26, pady=(8, 36))

        body = tk.Frame(shell, bg=C["bg"], padx=34, pady=27)
        body.pack(side="left", fill="both", expand=True)
        label(body, "SECURITY / GENERATOR", 9, "cyan", True).pack(anchor="w")
        label(body, "Create a stronger password.", 23, "text", True).pack(
            anchor="w", pady=(8, 3))
        label(body, "Unique, unpredictable, generated privately on your device.",
              10, "muted").pack(anchor="w", pady=(0, 24))

        password_card = tk.Frame(body, bg=C["panel"], padx=22, pady=18,
                                 highlightthickness=1,
                                 highlightbackground=C["line"])
        password_card.pack(fill="x")
        top = tk.Frame(password_card, bg=C["panel"])
        top.pack(fill="x")
        label(top, "YOUR NEW PASSWORD", 9, "muted", True,
              bg=C["panel"]).pack(side="left")
        label(top, "●  CRYPTOGRAPHIC RNG", 9, "cyan", True,
              bg=C["panel"]).pack(side="right")
        row = tk.Frame(password_card, bg=C["panel"])
        row.pack(fill="x", pady=(14, 14))
        self.password_entry = tk.Entry(
            row, textvariable=self.password, readonlybackground=C["panel"],
            bg=C["panel"], fg=C["text"], insertbackground=C["text"],
            font=("Consolas", 22, "bold"), relief="flat", bd=0,
            state="readonly", show="")
        self.password_entry.pack(side="left", fill="x", expand=True)
        self.visibility_button = button(row, "HIDE", self._toggle_visibility)
        self.visibility_button.configure(font=("Segoe UI", 9, "bold"), padx=12, pady=7)
        self.visibility_button.pack(side="right", padx=(12, 0))

        meter_header = tk.Frame(password_card, bg=C["panel"])
        meter_header.pack(fill="x")
        label(meter_header, "Estimated strength", 9, "muted",
              bg=C["panel"]).pack(side="left")
        self.strength_label = label(meter_header, "—", 10, "green", True,
                                    bg=C["panel"])
        self.strength_label.pack(side="right")
        self.meter = tk.Canvas(password_card, height=7, bg=C["line"],
                               highlightthickness=0, bd=0)
        self.meter.pack(fill="x", pady=(9, 0))
        self.meter.bind("<Configure>", lambda _event: self._update_meter())

        controls = tk.Frame(body, bg=C["panel"], padx=22, pady=18,
                            highlightthickness=1,
                            highlightbackground=C["line"])
        controls.pack(fill="x", pady=(16, 0))
        line = tk.Frame(controls, bg=C["panel"])
        line.pack(fill="x")
        label(line, "Password length", 12, "text", True,
              bg=C["panel"]).pack(side="left")
        length_badge = tk.Frame(line, bg=C["panel2"], padx=15, pady=5)
        length_badge.pack(side="right")
        label(length_badge, "", 13, "cyan", True,
              bg=C["panel2"], textvariable=self.length).pack()
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Secure.Horizontal.TScale", background=C["panel"],
                        troughcolor=C["line"], sliderlength=18,
                        sliderthickness=16)
        ttk.Scale(controls, from_=MIN_LENGTH, to=MAX_LENGTH,
                  value=15, orient="horizontal", style="Secure.Horizontal.TScale",
                  command=self._on_length).pack(fill="x", pady=(12, 7))
        ends = tk.Frame(controls, bg=C["panel"])
        ends.pack(fill="x")
        label(ends, str(MIN_LENGTH) + " characters", 9, "muted",
              bg=C["panel"]).pack(side="left")
        label(ends, str(MAX_LENGTH) + " characters", 9, "muted",
              bg=C["panel"]).pack(side="right")
        tk.Frame(controls, height=1, bg=C["line"]).pack(fill="x", pady=15)
        label(controls, "Character sets", 12, "text", True,
              bg=C["panel"]).pack(anchor="w", pady=(0, 11))
        grid = tk.Frame(controls, bg=C["panel"])
        grid.pack(fill="x")
        options = [
            ("lowercase", "Lowercase letters", "a–z"),
            ("uppercase", "Uppercase letters", "A–Z"),
            ("digits", "Numbers", "0–9"),
            ("symbols", "Special characters", "! @ # $"),
        ]
        for n, (key, title, detail) in enumerate(options):
            item = tk.Frame(grid, bg=C["panel2"], padx=9, pady=7)
            item.grid(row=n // 2, column=n % 2, sticky="ew", padx=4, pady=4)
            cb = tk.Checkbutton(item, text=title, variable=self.options[key],
                                command=self._on_option, bg=C["panel2"],
                                fg=C["text"], selectcolor=C["panel2"],
                                activebackground=C["panel2"],
                                activeforeground=C["text"],
                                highlightthickness=0, bd=0,
                                font=("Segoe UI", 10), cursor="hand2")
            cb.pack(side="left")
            label(item, detail, 9, "muted",
                  bg=C["panel2"]).pack(side="right")
        grid.columnconfigure(0, weight=1, uniform="options")
        grid.columnconfigure(1, weight=1, uniform="options")

        actions = tk.Frame(body, bg=C["bg"])
        actions.pack(fill="x", pady=(17, 0))
        button(actions, "✦  GENERATE PASSWORD", self._generate, True).pack(
            side="left", fill="x", expand=True)
        button(actions, "⧉  COPY", self._copy).pack(side="left", padx=(10, 0))
        label(body, "", 9, "muted", textvariable=self.status,
              wraplength=560, justify="left").pack(anchor="w", pady=(15, 0))
        label(body, "TIP  Use Ctrl+G to generate  •  Ctrl+C to copy",
              9, "muted").pack(anchor="w", pady=(7, 0))

    def _make_titlebar(self, parent):
        """Draw the violet-glass concept #2 with working window controls."""
        bar = tk.Frame(parent, bg="#19142F", height=52,
                       highlightthickness=1, highlightbackground="#61449A")
        bar.pack(side="top", fill="x")
        bar.pack_propagate(False)

        icon = tk.Canvas(bar, width=35, height=35, bg="#19142F",
                         bd=0, highlightthickness=0)
        icon.pack(side="left", padx=(18, 12), pady=8)
        # Minimal lavender padlock icon, vector-drawn and resolution-independent.
        icon.create_arc(10, 3, 26, 22, start=0, extent=180,
                        outline="#BE9BFF", width=3, style="arc")
        icon.create_rectangle(7, 16, 29, 32, fill="#392761",
                              outline="#BE9BFF", width=2)
        icon.create_oval(16, 22, 20, 26, fill="#E7D7FF", outline="")
        icon.create_rectangle(17, 25, 19, 29, fill="#E7D7FF", outline="")
        brand = tk.Frame(bar, bg="#19142F")
        brand.pack(side="left")
        name = label(brand, "SecurePass", 13, "text", True, bg="#19142F")
        name.pack(side="left")
        version = label(brand, " 2.3", 13, "cyan", True, bg="#19142F")
        version.pack(side="left")
        divider = label(brand, "   │   ", 11, "muted", bg="#19142F")
        divider.pack(side="left")
        sub = label(brand, "Password Studio", 10, "muted", bg="#19142F")
        sub.pack(side="left")
        buttons = tk.Frame(bar, bg="#19142F")
        buttons.pack(side="right", fill="y")
        for glyph, command, hover in (
            ("—", self._minimize, "#2B2545"),
            ("□", self._toggle_maximize, "#2B2545"),
            ("×", self.destroy, "#C74C8A"),
        ):
            b = tk.Label(buttons, text=glyph, bg="#19142F", fg=C["text"],
                         width=5, font=("Segoe UI", 13), cursor="hand2")
            b.pack(side="left", fill="y")
            b.bind("<Button-1>", lambda event, fn=command: fn())
            b.bind("<Enter>", lambda event, w=b, col=hover: w.configure(bg=col))
            b.bind("<Leave>", lambda event, w=b: w.configure(bg="#19142F"))
        for widget in (bar, icon, brand, name, version, divider, sub):
            widget.bind("<ButtonPress-1>", self._start_drag)
            widget.bind("<B1-Motion>", self._drag)
            widget.bind("<Double-Button-1>", lambda _event: self._toggle_maximize())
        tk.Frame(parent, height=2, bg="#7042B8").pack(side="top", fill="x")

    def _start_drag(self, event):
        if self._maximized:
            return
        self._drag_offset = (event.x_root - self.winfo_x(),
                             event.y_root - self.winfo_y())

    def _drag(self, event):
        if self._maximized or self._drag_offset is None:
            return
        x = event.x_root - self._drag_offset[0]
        y = event.y_root - self._drag_offset[1]
        self.geometry(f"+{x}+{y}")

    def _toggle_maximize(self):
        if not self._maximized:
            self._restore_geometry = self.geometry()
            self.geometry(f"{self.winfo_screenwidth()}x{self.winfo_screenheight()}+0+0")
            self._maximized = True
        else:
            if self._restore_geometry:
                self.geometry(self._restore_geometry)
            self._maximized = False

    def _minimize(self):
        # Tk cannot iconify an overrideredirect window without temporarily
        # restoring window-manager ownership.
        self.overrideredirect(False)
        self.iconify()
        self.bind("<Map>", self._restore_chrome_after_map, add="+")

    def _restore_chrome_after_map(self, _event):
        if self.state() == "normal" and self._custom_chrome:
            self.after(10, lambda: self.overrideredirect(True))
            self.after(20, self._show_on_taskbar)
            self.unbind("<Map>")

    def _show_on_taskbar(self):
        # Windows extended styles ensure frameless Tk windows get a taskbar icon.
        if sys.platform != "win32":
            return
        try:
            import ctypes
            from ctypes import wintypes
            user32 = ctypes.windll.user32
            hwnd = user32.GetParent(self.winfo_id())
            GWL_EXSTYLE = -20
            WS_EX_APPWINDOW = 0x00040000
            WS_EX_TOOLWINDOW = 0x00000080
            get_style = user32.GetWindowLongW
            set_style = user32.SetWindowLongW
            style = get_style(hwnd, GWL_EXSTYLE)
            set_style(hwnd, GWL_EXSTYLE,
                      (style & ~WS_EX_TOOLWINDOW) | WS_EX_APPWINDOW)
        except (OSError, AttributeError):
            pass

    def _on_length(self, value):
        self.length.set(max(MIN_LENGTH, min(MAX_LENGTH, round(float(value)))))
        self._update_meter()

    def _on_option(self):
        self._update_meter()

    def _toggle_visibility(self):
        self.visible = not self.visible
        self.password_entry.configure(show="" if self.visible else "●")
        self.visibility_button.configure(text="HIDE" if self.visible else "SHOW")

    def _update_meter(self):
        enabled = [chars for key, chars in CHARACTER_GROUPS.items()
                   if self.options[key].get()]
        pool = sum(len(chars) for chars in enabled)
        bits = self.length.get() * math.log2(pool) if pool > 1 else 0
        if bits >= 80:
            word, color = "EXCELLENT", C["green"]
        elif bits >= 60:
            word, color = "STRONG", C["cyan"]
        elif bits >= 40:
            word, color = "MODERATE", C["amber"]
        else:
            word, color = "WEAK", C["red"]
        self.strength_label.configure(text=f"{word}  ·  ~{bits:.0f} bits",
                                      fg=color)
        self.meter.delete("all")
        width = self.meter.winfo_width()
        if width > 1:
            self.meter.create_rectangle(0, 0,
                max(0, min(width, width * bits / 90)), 7,
                fill=color, outline="")

    def _generate(self):
        try:
            self.password.set(generate_password(
                self.length.get(),
                **{key: value.get() for key, value in self.options.items()}))
        except (ValueError, TypeError) as exc:
            self.status.set(str(exc))
            return
        self._update_meter()
        self.status.set("✓  Generated with Python secrets. Nothing was saved.")

    def _copy(self):
        value = self.password.get()
        if not value:
            self.status.set("Generate a password before copying.")
            return
        self.clipboard_clear()
        self.clipboard_append(value)
        self.update_idletasks()
        if self.copy_after_id is not None:
            self.after_cancel(self.copy_after_id)
        self.copy_after_id = self.after(30_000, lambda: self._clear_clipboard(value))
        self.status.set("✓  Copied. Auto-clear in 30 seconds if still unchanged.")

    def _clear_clipboard(self, expected):
        self.copy_after_id = None
        try:
            if self.clipboard_get() == expected:
                self.clipboard_clear()
                self.status.set("Clipboard cleared after 30 seconds.")
        except tk.TclError:
            pass

if __name__ == "__main__":
    SecurePassApp().mainloop()
