"""SecurePass dark-themed desktop password generator. No external dependencies."""
import tkinter as tk
from tkinter import ttk
from password_generator import MIN_LENGTH, MAX_LENGTH, generate_password

BG, CARD, TEXT, MUTED, ACCENT = "#10131c", "#1b2130", "#f4f6fb", "#9ba6bd", "#5c8cff"

class SecurePassApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("SecurePass | Password Generator")
        self.geometry("550x435")
        self.minsize(500, 420)
        self.configure(bg=BG)
        self.length = tk.IntVar(value=15)
        self.options = {name: tk.BooleanVar(value=True) for name in
                        ("lowercase", "uppercase", "digits", "symbols")}
        self.password = tk.StringVar(value="")
        self.status = tk.StringVar(value="Ready to generate a secure password.")
        self._build()
        self._generate()

    def _build(self):
        outer = tk.Frame(self, bg=BG, padx=30, pady=25)
        outer.pack(fill="both", expand=True)
        tk.Label(outer, text="SECUREPASS", fg=ACCENT, bg=BG,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w")
        tk.Label(outer, text="Strong passwords, made simple.", fg=TEXT, bg=BG,
                 font=("Segoe UI", 19, "bold")).pack(anchor="w", pady=(6, 18))
        box = tk.Frame(outer, bg=CARD, padx=18, pady=16)
        box.pack(fill="x")
        tk.Label(box, text="GENERATED PASSWORD", bg=CARD, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        tk.Entry(box, textvariable=self.password, readonlybackground=CARD,
                 state="readonly", fg=TEXT, relief="flat", bd=0,
                 font=("Consolas", 18), width=27).pack(fill="x", pady=(10, 0))
        length_row = tk.Frame(outer, bg=BG)
        length_row.pack(fill="x", pady=(20, 2))
        tk.Label(length_row, text="Password length", bg=BG, fg=TEXT,
                 font=("Segoe UI", 11, "bold")).pack(side="left")
        tk.Label(length_row, textvariable=self.length, bg=BG, fg=ACCENT,
                 font=("Segoe UI", 12, "bold")).pack(side="right")
        ttk.Scale(outer, from_=MIN_LENGTH, to=MAX_LENGTH, orient="horizontal",
                  command=lambda v: self.length.set(round(float(v)))).pack(fill="x", pady=(5, 14))
        options = tk.Frame(outer, bg=BG)
        options.pack(fill="x")
        names = {"lowercase": "Lowercase (a-z)", "uppercase": "Uppercase (A-Z)",
                 "digits": "Numbers (0-9)", "symbols": "Symbols (!@#...)"}
        for index, (key, label) in enumerate(names.items()):
            tk.Checkbutton(options, text=label, variable=self.options[key],
                           bg=BG, fg=TEXT, selectcolor=CARD, activebackground=BG,
                           activeforeground=TEXT, highlightthickness=0,
                           font=("Segoe UI", 10)).grid(
                               row=index // 2, column=index % 2, sticky="w",
                               padx=(0, 30), pady=4)
        buttons = tk.Frame(outer, bg=BG)
        buttons.pack(fill="x", pady=(18, 8))
        tk.Button(buttons, text="GENERATE", command=self._generate, bg=ACCENT,
                  fg="#ffffff", activebackground="#4576eb", relief="flat",
                  font=("Segoe UI", 11, "bold"), padx=22, pady=10,
                  cursor="hand2").pack(side="left")
        tk.Button(buttons, text="COPY", command=self._copy, bg=CARD,
                  fg=TEXT, activebackground="#30394f", relief="flat",
                  font=("Segoe UI", 11, "bold"), padx=22, pady=10,
                  cursor="hand2").pack(side="left", padx=10)
        tk.Label(outer, textvariable=self.status, fg=MUTED, bg=BG,
                 wraplength=480, font=("Segoe UI", 9)).pack(anchor="w")

    def _generate(self):
        try:
            self.password.set(generate_password(self.length.get(), **{
                key: value.get() for key, value in self.options.items()
            }))
        except (ValueError, TypeError) as exc:
            self.status.set(str(exc))
            return
        self.status.set("Generated locally with cryptographically secure randomness.")

    def _copy(self):
        if not self.password.get():
            self.status.set("Generate a password first.")
            return
        self.clipboard_clear()
        self.clipboard_append(self.password.get())
        self.update()
        self.status.set("Copied. Clipboard contents stay until replaced or cleared.")

if __name__ == "__main__":
    SecurePassApp().mainloop()
