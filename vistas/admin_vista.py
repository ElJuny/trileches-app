import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from vistas.modificar_usuario_vista import mostrar_modificar_usuario
from vistas.horarios_vista import mostrar_gestion_horarios
from controlador.admin_controlador import (
    obtener_usuario_admin,
    exportar_horarios_pdf,
)

import os

def mostrar_admin(usuario):
    ventana = tk.Tk()
    ventana.title("Panel de Administrador - Trileches Pastelería")
    ventana.geometry("640x420")
    ventana.resizable(False, False)
    ventana.configure(bg="#FFF0F5")
    ventana.iconbitmap(os.path.join(os.path.dirname(__file__), "..", "img", "trileches logo.ico"))

    frame = tk.Frame(ventana, bg="#FFDAB9", padx=10, pady=10, relief="groove", bd=0)
    frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

    ventana.grid_rowconfigure(0, weight=1)
    ventana.grid_columnconfigure(0, weight=1)
    for i in range(8):
        frame.grid_rowconfigure(i, weight=1)
    for j in range(2):
        frame.grid_columnconfigure(j, weight=1)

    perfil_frame = tk.Frame(frame, bg="#FFDAB9")
    perfil_frame.grid(row=0, column=1, sticky="ne", padx=(0,10), pady=(10,0))

    img_path = os.path.join(os.path.dirname(__file__), "..", "img", "person-circle.png")
    try:
        img = Image.open(img_path)
        img = img.resize((40, 40))
        perfil_img = ImageTk.PhotoImage(img)
        lbl_img = tk.Label(perfil_frame, image=perfil_img, bg="#FFDAB9")
        lbl_img.image = perfil_img
        lbl_img.pack(side="left", padx=(0,8))
    except Exception:
        lbl_img = tk.Label(perfil_frame, text="🍰", font=("Arial", 22), bg="#FFDAB9")
        lbl_img.pack(side="left", padx=(0,8))

    usuario_admin = obtener_usuario_admin(usuario)
    lbl_perfil = tk.Label(perfil_frame, text=f"Administrador: {usuario_admin}", font=("Arial", 17, "bold"), bg="#FFDAB9", fg="#8B4513")
    lbl_perfil.pack(side="left")

    def cerrar_sesion():
        ventana.destroy()
        from vistas.login_vista import mostrar_login
        mostrar_login()

    btn_cerrar = tk.Button(perfil_frame, text="Cerrar Sesión", font=("Arial", 12), bg="#8B4513", fg="white", command=cerrar_sesion)
    btn_cerrar.pack(side="left", padx=(12,0))

    btn_usuarios = tk.Button(frame, text="Gestión de empleados", font=("Arial", 15), bg="#FFB6C1", fg="#8B4513", command=mostrar_modificar_usuario)
    btn_usuarios.grid(row=2, column=0, columnspan=2, pady=8, sticky="nsew")

    btn_horarios = tk.Button(frame, text="Reporte de horarios", font=("Arial", 15), bg="#FFB6C1", fg="#8B4513", command=mostrar_gestion_horarios)
    btn_horarios.grid(row=3, column=0, columnspan=2, pady=8, sticky="nsew")

    btn_exportar_pdf = tk.Button(frame, text="Exportar a PDF", font=("Arial", 15), bg="#FFB6C1", fg="#8B4513",
        command=lambda: exportar_horarios_pdf(messagebox, __file__))
    btn_exportar_pdf.grid(row=4, column=0, columnspan=2, pady=8, sticky="nsew")

    tk.Label(frame, text="¡No es lo mismo una tres leches que una Trileches!", font=("Arial", 11, "italic"), bg="#FFDAB9", fg="#8B4513").grid(row=7, column=0, columnspan=2, pady=(10,0), sticky="nsew")

    ventana.mainloop()