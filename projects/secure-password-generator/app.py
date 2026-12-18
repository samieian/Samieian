"""SecurePass 2.4 — rounded island-style offline password studio."""
from __future__ import annotations

import math
import sys
import tkinter as tk

import customtkinter as ctk

from password_generator import CHARACTER_GROUPS, MAX_LENGTH, MIN_LENGTH, generate_password

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

P = {
    "bg": "#090A16", "surface": "#111126", "island": "#1B1936",
    "inner": "#242142", "stroke": "#3A315A", "title": "#17142F",
    "text": "#FAF7FF", "muted": "#ABA2C6", "purple": "#B89AFF",
    "purple_hover": "#D2B9FF", "green": "#54E5BA",
    "yellow": "#FFD48A", "red": "#FF8DAB",
}

class SecurePassApp(ctk.CTk):
    """Self-contained desktop UI. Passwords are never stored or transmitted."""

    def __init__(self):
        super().__init__()
        self.title("SecurePass 2.4 | Password Studio")
        self.geometry("1020x790")
        self.minsize(890, 720)
        self.configure(fg_color=P["bg"])
        self.length = tk.IntVar(value=15)
        self.options = {name: tk.BooleanVar(value=True) for name in CHARACTER_GROUPS}
        self.password = tk.StringVar()
        self.status = tk.StringVar(value="Private mode active · No passwords are saved.")
        self.visible = True
        self._drag_offset = None
        self._restore_geometry = None
        self._maximized = False
        self._clear_clipboard_id = None
        self._frameless = sys.platform == "win32"
        if self._frameless:
            self.overrideredirect(True)
            self.after(100, self._show_on_taskbar)
        self._build()
        self._generate()
        self.bind("<Control-g>", lambda _event: self._generate())
        self.bind("<Control-c>", lambda _event: self._copy())

    def _lbl(self, parent, text, size=12, color="text", weight="normal", **kwargs):
        return ctk.CTkLabel(parent, text=text, text_color=P.get(color, color),
                            font=ctk.CTkFont(family="Segoe UI", size=size,
                                             weight=weight), **kwargs)

    def _build(self):
        self.chrome = ctk.CTkFrame(self, fg_color="transparent")
        self.chrome.pack(fill="both", expand=True, padx=13, pady=12)
        if self._frameless:
            self._titlebar(self.chrome)

        self.layout = ctk.CTkFrame(self.chrome, fg_color="transparent")
        self.layout.pack(fill="both", expand=True, pady=(12, 0))

        sidebar = ctk.CTkFrame(self.layout, width=212, corner_radius=25,
                               fg_color=P["surface"], border_width=1,
                               border_color=P["stroke"])
        sidebar.pack(side="left", fill="y", padx=(0, 15))
        sidebar.pack_propagate(False)

        self._lbl(sidebar, "◈  SECUREPASS", 17, weight="bold").pack(
            anchor="w", padx=23, pady=(31, 4))
        self._lbl(sidebar, "PASSWORD STUDIO", 9, "purple", "bold").pack(
            anchor="w", padx=25)
        ctk.CTkFrame(sidebar, height=2, fg_color=P["stroke"]).pack(
            fill="x", padx=22, pady=(27, 24))
        self._nav(sidebar, "◉   Generator", selected=True)
        self._nav(sidebar, "◇   Privacy by design", selected=False)
        ctk.CTkFrame(sidebar, fg_color="transparent").pack(expand=True)
        ctk.CTkFrame(sidebar, width=166, height=1,
                     fg_color=P["stroke"]).pack(pady=(0, 19))
        self._lbl(sidebar, "●   OFFLINE & SECURE", 10, "green", "bold").pack(
            anchor="w", padx=23)
        self._lbl(sidebar, "No account · No tracking", 9, "muted").pack(
            anchor="w", padx=23, pady=(8, 29))

        main = ctk.CTkScrollableFrame(self.layout, corner_radius=25,
                                      fg_color=P["surface"],
                                      border_width=1, border_color=P["stroke"],
                                      scrollbar_button_color=P["stroke"])
        main.pack(fill="both", expand=True)
        content = ctk.CTkFrame(main, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=27, pady=25)

        top = ctk.CTkFrame(content, fg_color="transparent")
        top.pack(fill="x")
        self._lbl(top, "SECURITY  /  GENERATOR", 10, "purple", "bold").pack(
            side="left")
        badge = ctk.CTkFrame(top, fg_color=P["inner"], corner_radius=50)
        badge.pack(side="right")
        self._lbl(badge, "●  PRIVATE SESSION", 10, "green", "bold").pack(
            padx=14, pady=7)
        self._lbl(content, "Your password. Your control.", 26,
                  weight="bold").pack(anchor="w", pady=(13, 4))
        self._lbl(content, "Generate strong passwords locally — no cloud, no history.",
                  11, "muted").pack(anchor="w", pady=(0, 21))

        card = self._island(content)
        self._lbl(card, "GENERATED PASSWORD", 10, "muted", "bold").pack(
            anchor="w", padx=21, pady=(19, 7))
        password_row = ctk.CTkFrame(card, fg_color="transparent")
        password_row.pack(fill="x", padx=18, pady=(0, 12))
        self.output = ctk.CTkEntry(password_row, textvariable=self.password,
                                    height=55, corner_radius=15,
                                    fg_color=P["inner"], border_width=0,
                                    text_color=P["text"], show="",
                                    font=ctk.CTkFont(family="Consolas", size=22,
                                                     weight="bold"))
        self.output.pack(side="left", fill="x", expand=True)
        self.output.configure(state="readonly")
        self.eye = ctk.CTkButton(password_row, text="HIDE", width=70, height=48,
                                  corner_radius=14, command=self._toggle_visibility,
                                  fg_color=P["inner"], hover_color=P["stroke"],
                                  text_color=P["text"])
        self.eye.pack(side="left", padx=(10, 0))
        strength = ctk.CTkFrame(card, fg_color="transparent")
        strength.pack(fill="x", padx=21, pady=(0, 6))
        self._lbl(strength, "Estimated strength", 11, "muted").pack(side="left")
        self.strength = self._lbl(strength, "...", 11, "green", "bold")
        self.strength.pack(side="right")
        self.meter = ctk.CTkProgressBar(card, height=8, corner_radius=6,
                                        progress_color=P["green"],
                                        fg_color=P["stroke"])
        self.meter.pack(fill="x", padx=21, pady=(0, 21))

        settings = self._island(content, pady=(16, 0))
        head = ctk.CTkFrame(settings, fg_color="transparent")
        head.pack(fill="x", padx=21, pady=(18, 8))
        self._lbl(head, "Password length", 13, weight="bold").pack(side="left")
        chip = ctk.CTkFrame(head, fg_color=P["inner"], corner_radius=12)
        chip.pack(side="right")
        self._lbl(chip, "", 15, "purple", "bold",
                  textvariable=self.length).pack(padx=17, pady=7)
        self.slider = ctk.CTkSlider(settings, from_=MIN_LENGTH, to=MAX_LENGTH,
                                     number_of_steps=5,
                                     command=self._on_length,
                                     button_color=P["purple"],
                                     button_hover_color=P["purple_hover"],
                                     progress_color=P["purple"],
                                     fg_color=P["stroke"], height=20)
        self.slider.set(15)
        self.slider.pack(fill="x", padx=24, pady=10)
        limits = ctk.CTkFrame(settings, fg_color="transparent")
        limits.pack(fill="x", padx=24)
        self._lbl(limits, "10 characters", 10, "muted").pack(side="left")
        self._lbl(limits, "15 characters", 10, "muted").pack(side="right")
        ctk.CTkFrame(settings, height=1, fg_color=P["stroke"]).pack(
            fill="x", padx=21, pady=(19, 13))
        self._lbl(settings, "Include characters", 13, weight="bold").pack(
            anchor="w", padx=21, pady=(0, 9))

        grid = ctk.CTkFrame(settings, fg_color="transparent")
        grid.pack(fill="x", padx=17, pady=(0, 18))
        groups = (
            ("lowercase", "Lowercase letters", "a–z"),
            ("uppercase", "Uppercase letters", "A–Z"),
            ("digits", "Numbers", "0–9"),
            ("symbols", "Special symbols", "! @ #"),
        )
        for n, (key, title, detail) in enumerate(groups):
            box = ctk.CTkFrame(grid, corner_radius=15, fg_color=P["inner"])
            box.grid(row=n // 2, column=n % 2, sticky="ew", padx=4, pady=4)
            toggle = ctk.CTkCheckBox(
                box, text=title, variable=self.options[key],
                command=self._update_meter, checkbox_width=20,
                checkbox_height=20, corner_radius=6,
                fg_color=P["purple"], hover_color=P["purple_hover"],
                border_color=P["stroke"], text_color=P["text"],
                font=ctk.CTkFont("Segoe UI", 11))
            toggle.pack(side="left", padx=12, pady=14)
            self._lbl(box, detail, 10, "muted").pack(side="right", padx=12)
        grid.columnconfigure(0, weight=1, uniform="cols")
        grid.columnconfigure(1, weight=1, uniform="cols")

        actions = ctk.CTkFrame(content, fg_color="transparent")
        actions.pack(fill="x", pady=(17, 0))
        ctk.CTkButton(actions, text="✦   GENERATE PASSWORD",
                      height=53, corner_radius=17, command=self._generate,
                      fg_color=P["purple"], hover_color=P["purple_hover"],
                      text_color="#1E1535",
                      font=ctk.CTkFont("Segoe UI", 12, "bold")).pack(
                          side="left", fill="x", expand=True)
        ctk.CTkButton(actions, text="COPY", width=115, height=53,
                      corner_radius=17, command=self._copy,
                      fg_color=P["inner"], hover_color=P["stroke"],
                      text_color=P["text"],
                      font=ctk.CTkFont("Segoe UI", 12, "bold")).pack(
                          side="left", padx=(10, 0))
        self._lbl(content, "", 10, "muted", textvariable=self.status,
                  wraplength=600).pack(anchor="w", pady=(13, 0))
        self._lbl(content, "Ctrl+G: Generate    ·    Ctrl+C: Copy",
                  10, "muted").pack(anchor="w", pady=(8, 8))

    def _island(self, parent, pady=0):
        island = ctk.CTkFrame(parent, corner_radius=24,
                              fg_color=P["island"], border_width=1,
                              border_color=P["stroke"])
        island.pack(fill="x", pady=pady)
        return island

    def _nav(self, parent, title, selected=False):
        frame = ctk.CTkFrame(parent, corner_radius=13,
                             fg_color=P["inner"] if selected else "transparent")
        frame.pack(fill="x", padx=15, pady=4)
        self._lbl(frame, title, 11, "purple" if selected else "muted",
                  "bold" if selected else "normal").pack(
                      anchor="w", padx=13, pady=14)

    def _titlebar(self, parent):
        bar = ctk.CTkFrame(parent, height=59, corner_radius=23,
                            fg_color=P["title"], border_width=1,
                            border_color=P["stroke"])
        bar.pack(fill="x")
        bar.pack_propagate(False)
        icon = ctk.CTkFrame(bar, width=36, height=36, corner_radius=12,
                             fg_color=P["inner"])
        icon.pack(side="left", padx=(15, 11))
        icon.pack_propagate(False)
        # Compact vector padlock: matches the installed icon instead of a font glyph.
        lock = tk.Canvas(icon, width=30, height=30, bg=P["inner"],
                         highlightthickness=0, bd=0)
        lock.pack(expand=True)
        lock.create_arc(7, 2, 23, 24, start=0, extent=180,
                        outline=P["purple"], width=3, style="arc")
        lock.create_rectangle(5, 14, 25, 28, fill=P["inner"],
                              outline=P["purple"], width=2)
        lock.create_oval(13, 19, 17, 23, fill=P["purple"], outline="")
        lock.create_line(15, 22, 15, 25, fill=P["purple"], width=2)
        logo = self._lbl(bar, "SecurePass", 14, weight="bold")
        logo.pack(side="left")
        version = self._lbl(bar, "  2.4", 14, "purple", "bold")
        version.pack(side="left")
        name = self._lbl(bar, "   │   Password Studio", 11, "muted")
        name.pack(side="left")
        controls = ctk.CTkFrame(bar, fg_color="transparent")
        controls.pack(side="right", padx=9)
        for text, fn, hover in (
            ("—", self._minimize, P["inner"]),
            ("□", self._toggle_maximize, P["inner"]),
            ("×", self.destroy, "#9E3759"),
        ):
            ctk.CTkButton(controls, text=text, width=40, height=38,
                          corner_radius=12, command=fn, fg_color="transparent",
                          hover_color=hover, text_color=P["text"],
                          font=ctk.CTkFont("Segoe UI", 17)).pack(
                              side="left", padx=2)
        for widget in (bar, icon, lock, logo, version, name):
            widget.bind("<ButtonPress-1>", self._start_drag)
            widget.bind("<B1-Motion>", self._drag)
            widget.bind("<Double-Button-1>", lambda _e: self._toggle_maximize())

    def _start_drag(self, event):
        if not self._maximized:
            self._drag_offset = (event.x_root - self.winfo_x(),
                                 event.y_root - self.winfo_y())

    def _drag(self, event):
        if self._maximized or self._drag_offset is None:
            return
        self.geometry(f"+{event.x_root - self._drag_offset[0]}+"
                      f"{event.y_root - self._drag_offset[1]}")

    def _toggle_maximize(self):
        if self._maximized:
            self.geometry(self._restore_geometry)
            self._maximized = False
        else:
            self._restore_geometry = self.geometry()
            self.geometry(f"{self.winfo_screenwidth()}x"
                          f"{self.winfo_screenheight()}+0+0")
            self._maximized = True

    def _minimize(self):
        self.overrideredirect(False)
        self.iconify()
        self.bind("<Map>", self._restore_after_map, add="+")

    def _restore_after_map(self, _event):
        if self.state() == "normal" and self._frameless:
            self.after(10, lambda: self.overrideredirect(True))
            self.after(20, self._show_on_taskbar)
            self.unbind("<Map>")

    def _show_on_taskbar(self):
        if sys.platform != "win32":
            return
        try:
            import ctypes
            user32 = ctypes.windll.user32
            hwnd = user32.GetParent(self.winfo_id())
            exstyle = user32.GetWindowLongW(hwnd, -20)
            user32.SetWindowLongW(hwnd, -20,
                                 (exstyle & ~0x00000080) | 0x00040000)
        except (OSError, AttributeError):
            pass

    def _on_length(self, value):
        self.length.set(int(round(float(value))))
        self._update_meter()

    def _toggle_visibility(self):
        self.visible = not self.visible
        self.output.configure(state="normal", show="" if self.visible else "●")
        self.output.configure(state="readonly")
        self.eye.configure(text="HIDE" if self.visible else "SHOW")

    def _update_meter(self):
        chars = [group for name, group in CHARACTER_GROUPS.items()
                 if self.options[name].get()]
        pool = sum(map(len, chars))
        bits = self.length.get() * math.log2(pool) if pool > 1 else 0
        if bits >= 80:
            strength, color = "EXCELLENT", P["green"]
        elif bits >= 60:
            strength, color = "STRONG", P["purple"]
        elif bits >= 40:
            strength, color = "MODERATE", P["yellow"]
        else:
            strength, color = "WEAK", P["red"]
        self.strength.configure(text=f"{strength}   ·   ~{bits:.0f} bits",
                                 text_color=color)
        self.meter.configure(progress_color=color)
        self.meter.set(min(1.0, bits / 95))

    def _generate(self):
        try:
            self.password.set(generate_password(
                self.length.get(),
                **{name: value.get() for name, value in self.options.items()}))
        except (ValueError, TypeError) as err:
            self.status.set(str(err))
            return
        self._update_meter()
        self.status.set("✓  Cryptographically generated locally. Nothing saved.")

    def _copy(self):
        value = self.password.get()
        if not value:
            self.status.set("Generate a password first.")
            return
        self.clipboard_clear()
        self.clipboard_append(value)
        self.update_idletasks()
        if self._clear_clipboard_id:
            self.after_cancel(self._clear_clipboard_id)
        self._clear_clipboard_id = self.after(
            30000, lambda: self._clear_clipboard(value))
        self.status.set("Copied. Clipboard clears in 30 seconds if unchanged.")

    def _clear_clipboard(self, expected):
        self._clear_clipboard_id = None
        try:
            if self.clipboard_get() == expected:
                self.clipboard_clear()
                self.status.set("Clipboard cleared.")
        except tk.TclError:
            pass


if __name__ == "__main__":
    SecurePassApp().mainloop()
