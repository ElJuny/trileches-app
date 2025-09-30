import tkinter as tk
from tkinter import ttk, messagebox
from controlador.horario_controlador import cargar_horarios, eliminar_horario
from controlador.admin_controlador import exportar_horarios_pdf
import os

def mostrar_gestion_horarios():
    ventana = tk.Toplevel()
    ventana.iconbitmap(os.path.join(os.path.dirname(__file__), "..", "img", "trileches logo.ico"))
    ventana.resizable(False, False)
    ventana.configure(bg="#FFDAB9")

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

    tk.Label(frame, text="Reporte de horarios", font=("Arial", 18, "bold"), bg="#FFDAB9", fg="#8B4513").grid(row=0, column=1, columnspan=2, pady=(0, 15))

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

    tree = ttk.Treeview(frame, columns=("idhorarios", "horario_ing", "horario_sal", "usuario"), show="headings", height=7)
    tree.heading("idhorarios", text="ID Horario")
    tree.heading("horario_ing", text="Fecha de entrada")
    tree.heading("horario_sal", text="Fecha de salida")
    tree.heading("usuario", text="Empleado")
    tree.column("idhorarios", width=80, anchor="center")
    tree.column("horario_ing", width=180, anchor="center")
    tree.column("horario_sal", width=180, anchor="center")
    tree.column("usuario", width=120, anchor="center")
    tree.grid(row=1, column=1, columnspan=2, pady=10, sticky="ew")

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.grid(row=1, column=3, sticky="ns")

    cargar_horarios(tree)

    selected_id = tk.StringVar()

    def on_tree_select(event):
        item = tree.selection()
        if item:
            valores = tree.item(item, "values")
            selected_id.set(valores[0])
            btn_eliminar.config(state="normal")
        else:
            selected_id.set("")
            btn_eliminar.config(state="disabled")

    tree.bind("<<TreeviewSelect>>", on_tree_select)

    btn_eliminar = tk.Button(frame, text="Eliminar", width=15, state="disabled", font=("Arial", 12), bg="#FFB6C1", fg="#8B4513",
        command=lambda: eliminar_horario(selected_id.get(), tree, None, None, messagebox))
    btn_eliminar.grid(row=4, column=2, padx=10, pady=15)

    btn_exportar_pdf = tk.Button(frame, text="Exportar a PDF", width=20, font=("Arial", 12), bg="#FFB6C1", fg="#8B4513",
        command=lambda: exportar_horarios_pdf(messagebox, __file__))
    btn_exportar_pdf.grid(row=4, column=1, padx=5, pady=15)

    tk.Label(frame, text="Selecciona un horario de la lista para eliminar o exportar.", font=("Arial", 10), bg="#FFDAB9", fg="#8B4513").grid(row=6, column=1, columnspan=2, pady=(10,0))

    ventana.update_idletasks()
    ventana.geometry(f"{frame.winfo_reqwidth()}x{frame.winfo_reqheight()}")