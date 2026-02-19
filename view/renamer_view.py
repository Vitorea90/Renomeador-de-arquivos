import tkinter as tk
from tkinter import ttk, filedialog, messagebox


COLORS = {
    "bg":        "#1a1a2e",
    "surface":   "#16213e",
    "card":      "#0f3460",
    "accent":    "#e94560",
    "accent2":   "#533483",
    "text":      "#eaeaea",
    "subtext":   "#a0a0b0",
    "success":   "#4ecca3",
    "warning":   "#f5a623",
    "border":    "#2a2a4a",
    "highlight": "#22223b",
}

FONT_FAMILY = "Segoe UI"


class RenamerView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🗂️ Renomeador de Arquivos")
        self.geometry("820x600")
        self.minsize(680, 480)
        self.configure(bg=COLORS["bg"])
        self.resizable(True, True)

        self._build_styles()
        self._build_header()
        self._build_controls()
        self._build_table()
        self._build_footer()

    # ─── Styles ────────────────────────────────────────────────────────────────

    def _build_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure("TFrame", background=COLORS["bg"])

        style.configure(
            "Treeview",
            background=COLORS["surface"],
            foreground=COLORS["text"],
            fieldbackground=COLORS["surface"],
            rowheight=30,
            font=(FONT_FAMILY, 10),
            borderwidth=0,
        )
        style.configure(
            "Treeview.Heading",
            background=COLORS["card"],
            foreground=COLORS["text"],
            font=(FONT_FAMILY, 10, "bold"),
            borderwidth=0,
        )
        style.map("Treeview", background=[("selected", COLORS["accent2"])])

        style.configure(
            "Vertical.TScrollbar",
            background=COLORS["card"],
            troughcolor=COLORS["surface"],
            arrowcolor=COLORS["text"],
        )

    # ─── Header ────────────────────────────────────────────────────────────────

    def _build_header(self):
        header = tk.Frame(self, bg=COLORS["card"], pady=14)
        header.pack(fill="x")

        tk.Label(
            header,
            text="🗂️  Renomeador de Arquivos",
            font=(FONT_FAMILY, 18, "bold"),
            bg=COLORS["card"],
            fg=COLORS["text"],
        ).pack()
        tk.Label(
            header,
            text="Selecione uma pasta, informe o trecho a remover e renomeie em lote",
            font=(FONT_FAMILY, 10),
            bg=COLORS["card"],
            fg=COLORS["subtext"],
        ).pack(pady=(2, 0))

    # ─── Controls ──────────────────────────────────────────────────────────────

    def _build_controls(self):
        ctrl = tk.Frame(self, bg=COLORS["bg"], padx=20, pady=16)
        ctrl.pack(fill="x")

        # Row 1 – folder
        row1 = tk.Frame(ctrl, bg=COLORS["bg"])
        row1.pack(fill="x", pady=(0, 8))

        tk.Label(row1, text="Pasta:", font=(FONT_FAMILY, 10, "bold"),
                 bg=COLORS["bg"], fg=COLORS["subtext"], width=8, anchor="w").pack(side="left")

        self.folder_var = tk.StringVar()
        self.folder_entry = tk.Entry(
            row1, textvariable=self.folder_var,
            font=(FONT_FAMILY, 10), bg=COLORS["surface"], fg=COLORS["text"],
            insertbackground=COLORS["text"], relief="flat",
            highlightthickness=1, highlightcolor=COLORS["accent"],
            highlightbackground=COLORS["border"],
        )
        self.folder_entry.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))

        self.btn_browse = self._make_button(row1, "📂  Procurar", COLORS["card"])
        self.btn_browse.pack(side="left")

        # Row 2 – text to remove
        row2 = tk.Frame(ctrl, bg=COLORS["bg"])
        row2.pack(fill="x")

        tk.Label(row2, text="Remover:", font=(FONT_FAMILY, 10, "bold"),
                 bg=COLORS["bg"], fg=COLORS["subtext"], width=8, anchor="w").pack(side="left")

        self.remove_var = tk.StringVar()
        self.remove_entry = tk.Entry(
            row2, textvariable=self.remove_var,
            font=(FONT_FAMILY, 10), bg=COLORS["surface"], fg=COLORS["text"],
            insertbackground=COLORS["text"], relief="flat",
            highlightthickness=1, highlightcolor=COLORS["accent"],
            highlightbackground=COLORS["border"],
        )
        self.remove_entry.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))

        self.btn_preview = self._make_button(row2, "👁  Visualizar", COLORS["accent2"])
        self.btn_preview.pack(side="left", padx=(0, 6))

        self.btn_rename = self._make_button(row2, "✅  Renomear", COLORS["accent"])
        self.btn_rename.pack(side="left")

    # ─── Table ─────────────────────────────────────────────────────────────────

    def _build_table(self):
        wrapper = tk.Frame(self, bg=COLORS["bg"], padx=20)
        wrapper.pack(fill="both", expand=True)

        # Tag legend bar
        legend = tk.Frame(wrapper, bg=COLORS["highlight"], pady=4)
        legend.pack(fill="x", pady=(0, 6))
        self._legend_dot(legend, COLORS["success"], "Será renomeado")
        self._legend_dot(legend, COLORS["subtext"],  "Sem alteração")

        # Treeview
        cols = ("original", "novo")
        self.tree = ttk.Treeview(wrapper, columns=cols, show="headings",
                                 selectmode="none")
        self.tree.heading("original", text="Nome Original")
        self.tree.heading("novo",     text="Novo Nome")
        self.tree.column("original", width=380, minwidth=200)
        self.tree.column("novo",     width=380, minwidth=200)

        self.tree.tag_configure("changed",   foreground=COLORS["success"])
        self.tree.tag_configure("unchanged", foreground=COLORS["subtext"])

        sb = ttk.Scrollbar(wrapper, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)

        self.tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

    def _legend_dot(self, parent, color, label):
        f = tk.Frame(parent, bg=COLORS["highlight"])
        f.pack(side="left", padx=12)
        tk.Label(f, text="●", fg=color, bg=COLORS["highlight"],
                 font=(FONT_FAMILY, 10)).pack(side="left")
        tk.Label(f, text=label, fg=COLORS["subtext"], bg=COLORS["highlight"],
                 font=(FONT_FAMILY, 9)).pack(side="left", padx=(2, 0))

    # ─── Footer ────────────────────────────────────────────────────────────────

    def _build_footer(self):
        self.status_var = tk.StringVar(value="Aguardando...")
        footer = tk.Frame(self, bg=COLORS["surface"], pady=8, padx=20)
        footer.pack(fill="x", side="bottom")
        tk.Label(footer, textvariable=self.status_var,
                 font=(FONT_FAMILY, 9), bg=COLORS["surface"],
                 fg=COLORS["subtext"], anchor="w").pack(fill="x")

    # ─── Helpers ───────────────────────────────────────────────────────────────

    def _make_button(self, parent, text, color):
        btn = tk.Button(
            parent, text=text, font=(FONT_FAMILY, 9, "bold"),
            bg=color, fg=COLORS["text"], activebackground=COLORS["accent2"],
            activeforeground=COLORS["text"], relief="flat", cursor="hand2",
            padx=14, pady=6, bd=0,
        )
        btn.bind("<Enter>", lambda e: btn.config(bg=COLORS["accent2"]))
        btn.bind("<Leave>", lambda e: btn.config(bg=color))
        return btn

    # ─── Public helpers ────────────────────────────────────────────────────────

    def ask_folder(self) -> str:
        return filedialog.askdirectory(title="Selecione a pasta com os arquivos")

    def update_table(self, previews: list[dict]):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for p in previews:
            tag = "changed" if p["changed"] else "unchanged"
            self.tree.insert("", "end", values=(p["original"], p["new"]), tags=(tag,))

    def set_status(self, msg: str):
        self.status_var.set(msg)

    def show_info(self, title: str, msg: str):
        messagebox.showinfo(title, msg)

    def show_error(self, title: str, msg: str):
        messagebox.showerror(title, msg)
