import tkinter as tk
from tkinter import ttk, messagebox
from controlador.registro_salida_controlador import (
    obtener_id_usuario,
    cargar_horarios_usuario,
    registrar_salida_usuario,
    puede_registrar_salida_hoy
)
import os

def mostrar_registro_salida(usuario):
    ventana = tk.Toplevel()
    ventana.title("Registrar Horario de Salida - Trileches Pastelería")
    ventana.iconbitmap(os.path.join(os.path.dirname(__file__), "..", "img", "trileches logo.ico"))
    ventana.resizable(False, False)
    ventana.configure(bg="#FFDAB9")

    frame = tk.Frame(ventana, bg="#FFDAB9", relief="groove", bd=0)
    frame.pack(fill="both", expand=True)

    tk.Label(frame, text="Registrar horario de salida", font=("Arial", 16, "bold"), bg="#FFDAB9", fg="#8B4513").grid(row=0, column=0, columnspan=5, pady=(15, 0))

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", background="#FFF0F5", foreground="#333", rowheight=28, fieldbackground="#FFF0F5", font=("Arial", 11))
    style.configure("Treeview.Heading", background="#8B4513", foreground="white", font=("Arial", 12, "bold"))
    style.map("Treeview", background=[("selected", "#FFB6C1")])

    id_usuario = obtener_id_usuario(usuario)
    if id_usuario is None:
        messagebox.showerror("Error", "Usuario no encontrado.")
        ventana.destroy()
        return

    tree = ttk.Treeview(frame, columns=("idhorarios", "horario_ing", "horario_sal", "ID"), show="headings", height=8)
    tree.heading("idhorarios", text="ID Horario")
    tree.heading("horario_ing", text="Horario de Entrada")
    tree.heading("horario_sal", text="Horario de Salida")
    tree.heading("ID", text="ID Usuario")
    tree.column("idhorarios", width=80, anchor="center")
    tree.column("horario_ing", width=180, anchor="center")
    tree.column("horario_sal", width=180, anchor="center")
    tree.column("ID", width=100, anchor="center")
    tree.grid(row=1, column=0, columnspan=4, pady=10, sticky="ew")

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.grid(row=1, column=4, sticky="ns")

    cargar_horarios_usuario(tree, id_usuario)

    selected_item = [None]

    def on_tree_select(event):
        item = tree.selection()
        if item:
            selected_item[0] = item[0]
            btn_registrar.config(state="normal")
        else:
            selected_item[0] = None
            btn_registrar.config(state="disabled")

    tree.bind("<<TreeviewSelect>>", on_tree_select)

    def registrar_salida():
        item_id = selected_item[0]
        if not item_id:
            messagebox.showerror("Error", "Selecciona una fila para registrar la salida.")
            return
        if not puede_registrar_salida_hoy(id_usuario):
            messagebox.showwarning("Límite alcanzado", "Solo puedes registrar el horario de salida dos veces por día.")
            return
        exito, mensaje = registrar_salida_usuario(tree, item_id, id_usuario)
        if exito:
            messagebox.showinfo("Éxito", mensaje)
            cargar_horarios_usuario(tree, id_usuario)
            btn_registrar.config(state="disabled")
        else:
            messagebox.showerror("Error", mensaje)

    btn_registrar = tk.Button(frame, text="Registrar salida", font=("Arial", 12), bg="#FFB6C1", fg="#8B4513", width=25, state="disabled", command=registrar_salida)
    btn_registrar.grid(row=2, column=0, columnspan=4, pady=15)

    tk.Label(frame, text="Selecciona una fila y pulsa el botón para registrar la salida.\nSe usará la fecha y hora actual de tu computadora.", font=("Arial", 10), bg="#FFDAB9", fg="#8B4513").grid(row=3, column=0, columnspan=5, pady=(0,15))

    ventana.update_idletasks()
    ventana.geometry(f"{frame.winfo_reqwidth()}x{frame.winfo_reqheight()}")