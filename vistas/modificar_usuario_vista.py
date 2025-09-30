import tkinter as tk
from tkinter import ttk, messagebox
from controlador.usuario_controlador import (
    cargar_usuarios,
    agregar_usuario,
    actualizar_usuario,
    eliminar_usuario
)
import os

def mostrar_modificar_usuario():
    ventana = tk.Toplevel()
    ventana.title("Gestión de empleados - Trileches Pastelería")
    ventana.resizable(False, False)
    ventana.configure(bg="#FFDAB9")
    ventana.iconbitmap(os.path.join(os.path.dirname(__file__), "..", "img", "trileches logo.ico"))

    frame = tk.Frame(ventana, bg="#FFDAB9", relief="groove", bd=0)
    frame.pack(fill="both", expand=True)

    # Logo y título
    img_path = os.path.join(os.path.dirname(__file__), "..", "img", "logo_trileches.jpg")
    try:
        img = tk.PhotoImage(file=img_path)
        lbl_img = tk.Label(frame, image=img, bg="#FFDAB9")
        lbl_img.image = img
        lbl_img.grid(row=0, column=0, rowspan=2, padx=(0,15), pady=(0,10))
    except Exception:
        lbl_img = tk.Label(frame, text="", font=("Arial", 22), bg="#FFDAB9")
        lbl_img.grid(row=0, column=0, rowspan=2, padx=(0,15), pady=(0,10))

    tk.Label(frame, text="Gestión de empleados", font=("Arial", 18, "bold"), bg="#FFDAB9", fg="#8B4513").grid(row=0, column=1, columnspan=2, pady=(0, 15))

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview",
        background="#FFF0F5",
        foreground="#333",
        rowheight=28,
        fieldbackground="#FFF0F5",
        font=("Arial", 11)
    )
    style.configure("Treeview.Heading",
        background="#8B4513",
        foreground="white",
        font=("Arial", 12, "bold")
    )
    style.map("Treeview", background=[("selected", "#FFB6C1")])

    tree = ttk.Treeview(frame, columns=("ID", "Usuario", "Contraseña", "Nombre", "Apellido", "Cedula", "Telefono"), show="headings", height=7)
    tree.heading("ID", text="ID")
    tree.heading("Usuario", text="Usuario")
    tree.heading("Contraseña", text="Contraseña")
    tree.heading("Nombre", text="Nombre")
    tree.heading("Apellido", text="Apellido")
    tree.heading("Cedula", text="Cédula")
    tree.heading("Telefono", text="Teléfono")
    tree.column("ID", width=40, anchor="center")
    tree.column("Usuario", width=120, anchor="center")
    tree.column("Contraseña", width=120, anchor="center")
    tree.column("Nombre", width=120, anchor="center")
    tree.column("Apellido", width=120, anchor="center")
    tree.column("Cedula", width=100, anchor="center")
    tree.column("Telefono", width=100, anchor="center")
    tree.grid(row=1, column=1, columnspan=2, pady=10, sticky="ew")

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.grid(row=1, column=3, sticky="ns")

    cargar_usuarios(tree)

    labels = ["Usuario", "Contraseña", "Nombre", "Apellido", "Cédula", "Teléfono"]
    entries = []

    def solo_numeros(texto):
        return texto.isdigit() or texto == ""
    vcmd_num = ventana.register(solo_numeros)

    for i, label in enumerate(labels):
        tk.Label(frame, text=f"{label}:", font=("Arial", 12), bg="#FFDAB9").grid(row=2+i, column=1, sticky="e", padx=5, pady=5)
        if label in ["Cédula", "Teléfono"]:
            entry = tk.Entry(frame, font=("Arial", 12), width=22, validate="key", validatecommand=(vcmd_num, "%P"))
        else:
            entry = tk.Entry(frame, font=("Arial", 12), width=22)
        entry.grid(row=2+i, column=2, padx=5, pady=5)
        entries.append(entry)
    entry_usuario, entry_contrasena, entry_nombre, entry_apellido, entry_cedula, entry_telefono = entries

    selected_id = tk.StringVar()

    def on_tree_select(event):
        item = tree.selection()
        if item:
            valores = tree.item(item, "values")
            selected_id.set(valores[0])
            for entry, valor in zip(entries, valores[1:]):
                entry.delete(0, tk.END)
                entry.insert(0, valor)

    tree.bind("<<TreeviewSelect>>", on_tree_select)

    def agregar_usuario_vista():
        if messagebox.askyesno("Confirmar", "¿Estás seguro de agregar este empleado?"):
            exito, mensaje = agregar_usuario(
                entry_usuario.get(), entry_contrasena.get(), entry_nombre.get(),
                entry_apellido.get(), entry_cedula.get(), entry_telefono.get(),
                tree, entries
            )
            if exito:
                messagebox.showinfo("Éxito", mensaje)
            else:
                messagebox.showwarning("Error", mensaje)

    def actualizar_usuario_vista():
        if messagebox.askyesno("Confirmar", "¿Estás seguro de actualizar este empleado?"):
            exito, mensaje = actualizar_usuario(
                selected_id.get(), entry_usuario.get(), entry_contrasena.get(),
                entry_nombre.get(), entry_apellido.get(), entry_cedula.get(), entry_telefono.get(),
                tree
            )
            if exito:
                messagebox.showinfo("Éxito", mensaje)
            else:
                messagebox.showwarning("Error", mensaje)

    def eliminar_usuario_vista():
        if messagebox.askyesno("Confirmar", "¿Estás seguro de eliminar este empleado?"):
            exito, mensaje = eliminar_usuario(selected_id.get(), tree, entries)
            if exito:
                messagebox.showinfo("Éxito", mensaje)
            else:
                messagebox.showwarning("Error", mensaje)

    btn_frame = tk.Frame(frame, bg="#FFDAB9")
    btn_frame.grid(row=8, column=1, columnspan=2, pady=10)
    btn_agregar = tk.Button(btn_frame, text="Agregar", width=12, font=("Arial", 12), bg="#FFB6C1", fg="#8B4513",
        command=agregar_usuario_vista)
    btn_agregar.pack(side="left", padx=5)
    btn_actualizar = tk.Button(btn_frame, text="Actualizar", width=12, font=("Arial", 12), bg="#FFB6C1", fg="#8B4513",
        command=actualizar_usuario_vista)
    btn_actualizar.pack(side="left", padx=5)
    btn_eliminar = tk.Button(btn_frame, text="Eliminar", width=12, font=("Arial", 12), bg="#FFB6C1", fg="#8B4513",
        command=eliminar_usuario_vista)
    btn_eliminar.pack(side="left", padx=5)

    def limpiar_formulario():
        for entry in entries:
            entry.delete(0, tk.END)

    btn_limpiar = tk.Button(btn_frame, text="Limpiar", width=12, font=("Arial", 12), bg="#FFB6C1", fg="#8B4513",
        command=limpiar_formulario)
    btn_limpiar.pack(side="left", padx=5)

    tk.Label(frame, text="Selecciona un empleado de la lista para editar o eliminar.", font=("Arial", 10), bg="#FFDAB9", fg="#8B4513").grid(row=9, column=1, columnspan=2, pady=(10,0))

    ventana.update_idletasks()
    ventana.geometry(f"{frame.winfo_reqwidth()}x{frame.winfo_reqheight()}")