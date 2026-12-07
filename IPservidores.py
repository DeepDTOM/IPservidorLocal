import json
import os
import tkinter as tk
from tkinter import messagebox, ttk
import webbrowser

DATA_FILE = "matrix_lan_nodes.json"

# Paleta estilo Matrix
BG_MAIN = "#050A06"
BG_PANEL = "#0B140D"
BG_INPUT = "#08120A"
FG_GREEN = "#00FF41"
FG_DIM = "#00B830"
FG_MUTED = "#4B7A54"
ACCENT_DARK = "#0F2915"
BORDER_GREEN = "#1A5E2A"


class MatrixLanLauncher:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("MATRIX // LAN NODE LAUNCHER")
        self.root.geometry("760x500")
        self.root.minsize(640, 420)
        self.root.configure(bg=BG_MAIN)

        self.nodes: list[dict] = self.load_nodes()
        self._build_ui()
        self._refresh_list()

    def load_nodes(self) -> list[dict]:
        """Carga la lista de nodos desde el archivo local."""
        if not os.path.exists(DATA_FILE):
            return []
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            messagebox.showwarning(
                "Advertencia",
                f"No se pudo leer '{DATA_FILE}'. Se iniciará una lista vacía.",
            )
            return []

    def save_nodes(self) -> None:
        """
        Guarda la lista en disco.
        Estructura pensada para envolver o cifrar fácilmente en el futuro
        (por ejemplo, codificando los bytes JSON con base64 o Fernet/AES).
        """
        payload = {
            "version": 1,
            "encoded": False,
            "nodes": self.nodes,
        }
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)

    def _build_ui(self) -> None:
        font_title = ("Consolas", 16, "bold")
        font_header = ("Consolas", 10, "bold")
        font_mono = ("Consolas", 10)
        font_btn = ("Consolas", 10, "bold")

        # Cabecera
        header = tk.Frame(self.root, bg=BG_MAIN, padx=16, pady=12)
        header.pack(fill=tk.X)

        tk.Label(
            header,
            text="> LOCAL NETWORK NODE TERMINAL",
            font=font_title,
            fg=FG_GREEN,
            bg=BG_MAIN,
            anchor="w",
        ).pack(side=tk.LEFT)

        tk.Label(
            header,
            text="[STATUS: ONLINE]",
            font=font_header,
            fg=FG_DIM,
            bg=BG_MAIN,
            anchor="e",
        ).pack(side=tk.RIGHT)

        # Formulario de alta
        form_frame = tk.LabelFrame(
            self.root,
            text=" [ AÑADIR NUEVO NODO LAN ] ",
            font=font_header,
            fg=FG_GREEN,
            bg=BG_PANEL,
            bd=1,
            relief=tk.SOLID,
            highlightbackground=BORDER_GREEN,
            padx=12,
            pady=10,
        )
        form_frame.pack(fill=tk.X, padx=16, pady=(0, 10))

        tk.Label(form_frame, text="NOMBRE:", font=font_mono, fg=FG_DIM, bg=BG_PANEL).grid(
            row=0, column=0, sticky="w", padx=(0, 6)
        )
        self.entry_name = tk.Entry(
            form_frame,
            font=font_mono,
            fg=FG_GREEN,
            bg=BG_INPUT,
            insertbackground=FG_GREEN,
            relief=tk.FLAT,
            width=20,
        )
        self.entry_name.grid(row=0, column=1, padx=(0, 12), ipady=4)

        tk.Label(form_frame, text="IP:", font=font_mono, fg=FG_DIM, bg=BG_PANEL).grid(
            row=0, column=2, sticky="w", padx=(0, 6)
        )
        self.entry_ip = tk.Entry(
            form_frame,
            font=font_mono,
            fg=FG_GREEN,
            bg=BG_INPUT,
            insertbackground=FG_GREEN,
            relief=tk.FLAT,
            width=18,
        )
        self.entry_ip.grid(row=0, column=3, padx=(0, 12), ipady=4)

        tk.Label(form_frame, text="PUERTO:", font=font_mono, fg=FG_DIM, bg=BG_PANEL).grid(
            row=0, column=4, sticky="w", padx=(0, 6)
        )
        self.entry_port = tk.Entry(
            form_frame,
            font=font_mono,
            fg=FG_GREEN,
            bg=BG_INPUT,
            insertbackground=FG_GREEN,
            relief=tk.FLAT,
            width=8,
        )
        self.entry_port.grid(row=0, column=5, padx=(0, 12), ipady=4)

        btn_add = tk.Button(
            form_frame,
            text="+ GUARDAR",
            font=font_btn,
            fg=BG_MAIN,
            bg=FG_GREEN,
            activebackground=FG_DIM,
            activeforeground=BG_MAIN,
            relief=tk.FLAT,
            cursor="hand2",
            padx=12,
            pady=4,
            command=self.add_node,
        )
        btn_add.grid(row=0, column=6, sticky="e")

        self.entry_port.bind("<Return>", lambda _e: self.add_node())

        # Estilo de tabla estilo Matrix
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Matrix.Treeview",
            background=BG_PANEL,
            foreground=FG_GREEN,
            fieldbackground=BG_PANEL,
            bordercolor=BORDER_GREEN,
            rowheight=28,
            font=font_mono,
        )
        style.configure(
            "Matrix.Treeview.Heading",
            background=ACCENT_DARK,
            foreground=FG_GREEN,
            bordercolor=BORDER_GREEN,
            font=font_header,
        )
        style.map(
            "Matrix.Treeview",
            background=[("selected", ACCENT_DARK)],
            foreground=[("selected", "#7CFF9E")],
        )

        # Lista de nodos guardados
        list_frame = tk.Frame(self.root, bg=BG_MAIN, padx=16)
        list_frame.pack(fill=tk.BOTH, expand=True)

        columns = ("name", "ip", "port", "url")
        self.tree = ttk.Treeview(
            list_frame,
            columns=columns,
            show="headings",
            style="Matrix.Treeview",
            selectmode="browse",
        )
        self.tree.heading("name", text="NOMBRE")
        self.tree.heading("ip", text="DIRECCIÓN IP")
        self.tree.heading("port", text="PUERTO")
        self.tree.heading("url", text="DESTINO")

        self.tree.column("name", width=180, anchor="w")
        self.tree.column("ip", width=150, anchor="w")
        self.tree.column("port", width=90, anchor="center")
        self.tree.column("url", width=260, anchor="w")

        scrollbar = tk.Scrollbar(
            list_frame,
            orient=tk.VERTICAL,
            command=self.tree.yview,
            bg=ACCENT_DARK,
            troughcolor=BG_MAIN,
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree.bind("<Double-1>", lambda _e: self.go_to_selected())

        # Barra de acciones inferiores
        actions = tk.Frame(self.root, bg=BG_MAIN, padx=16, pady=12)
        actions.pack(fill=tk.X)

        btn_go = tk.Button(
            actions,
            text=">> IR A DIRECCIÓN",
            font=font_btn,
            fg=BG_MAIN,
            bg=FG_GREEN,
            activebackground=FG_DIM,
            activeforeground=BG_MAIN,
            relief=tk.FLAT,
            cursor="hand2",
            padx=14,
            pady=6,
            command=self.go_to_selected,
        )
        btn_go.pack(side=tk.LEFT, padx=(0, 10))

        btn_delete = tk.Button(
            actions,
            text="X ELIMINAR",
            font=font_btn,
            fg=FG_GREEN,
            bg=BG_PANEL,
            activebackground=ACCENT_DARK,
            activeforeground=FG_GREEN,
            highlightbackground=BORDER_GREEN,
            highlightthickness=1,
            relief=tk.FLAT,
            cursor="hand2",
            padx=12,
            pady=6,
            command=self.delete_selected,
        )
        btn_delete.pack(side=tk.LEFT)

        tk.Label(
            actions,
            text=f"ARCHIVO: {DATA_FILE}  |  DOBLE CLIC PARA CONECTAR",
            font=("Consolas", 9),
            fg=FG_MUTED,
            bg=BG_MAIN,
        ).pack(side=tk.RIGHT)

    def _refresh_list(self) -> None:
        for item in self.tree.get_children():
            self.tree.delete(item)

        for idx, node in enumerate(self.nodes):
            url = f"http://{node['ip']}:{node['port']}"
            self.tree.insert(
                "",
                tk.END,
                iid=str(idx),
                values=(node["name"], node["ip"], node["port"], url),
            )

    def add_node(self) -> None:
        name = self.entry_name.get().strip()
        ip = self.entry_ip.get().strip()
        port_raw = self.entry_port.get().strip()

        if not name or not ip or not port_raw:
            messagebox.showwarning("Datos incompletos", "Completa nombre, IP y puerto.")
            return

        if not port_raw.isdigit() or not (1 <= int(port_raw) <= 65535):
            messagebox.showwarning(
                "Puerto inválido", "El puerto debe ser un número entre 1 y 65535."
            )
            return

        self.nodes.append(
            {
                "name": name,
                "ip": ip,
                "port": int(port_raw),
            }
        )
        self.save_nodes()
        self._refresh_list()

        self.entry_name.delete(0, tk.END)
        self.entry_ip.delete(0, tk.END)
        self.entry_port.delete(0, tk.END)
        self.entry_name.focus_set()

    def _get_selected_index(self) -> int | None:
        selection = self.tree.selection()
        if not selection:
            messagebox.showinfo("Sin selección", "Selecciona un nodo de la lista primero.")
            return None
        return int(selection[0])

    def go_to_selected(self) -> None:
        idx = self._get_selected_index()
        if idx is None:
            return
        node = self.nodes[idx]
        url = f"http://{node['ip']}:{node['port']}"
        webbrowser.open(url)

    def delete_selected(self) -> None:
        idx = self._get_selected_index()
        if idx is None:
            return
        node = self.nodes[idx]
        confirm = messagebox.askyesno(
            "Confirmar borrado", f"¿Eliminar '{node['name']}' ({node['ip']}:{node['port']})?"
        )
        if confirm:
            self.nodes.pop(idx)
            self.save_nodes()
            self._refresh_list()


if __name__ == "__main__":
    root = tk.Tk()
    app = MatrixLanLauncher(root)
    root.mainloop()