import tkinter as tk
from tkinter import ttk, messagebox
from controlador.registro_horario_controlador import (
    obtener_id_usuario,
    cargar_horarios,
    puede_registrar_hoy,
    registrar_horario_entrada,
    registrar_entrada
)
from datetime import datetime
import os

def mostrar_registro_horario(usuario):
    ventana = tk.Toplevel()
    ventana.title("Registrar Horario de Entrada - Trileches Pastelería")
    ventana.iconbitmap(os.path.join(os.path.dirname(__file__), "..", "img", "trileches logo.ico"))
    ventana.resizable(False, False)
    ventana.configure(bg="#FFF0F5")

    ventana.update_idletasks()
    x = (ventana.winfo_screenwidth() // 2) - (350 // 2)
    y = (ventana.winfo_screenheight() // 2) - (200 // 2)
    ventana.geometry(f"350x200+{x}+{y}")

    frame = tk.Frame(ventana, bg="#FFDAB9", padx=20, pady=20, relief="groove", bd=0)
    frame.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(frame, text="Registrar horario de entrada actual", font=("Arial", 14, "bold"), bg="#FFDAB9", fg="#8B4513").pack(pady=(0, 15))

    def registrar_horario():
        id_usuario = obtener_id_usuario(usuario)
        if id_usuario is None:
            messagebox.showerror("Error", "Usuario no encontrado. No se puede registrar el horario.")
            return
        exito, mensaje = registrar_horario_entrada(id_usuario)
        if exito:
            messagebox.showinfo("Éxito", mensaje)
            ventana.destroy()
        else:
            messagebox.showwarning("Límite alcanzado", mensaje)

    btn_registrar = tk.Button(frame, text="Registrar horario de entrada", font=("Arial", 12), bg="#FFB6C1", fg="#8B4513", width=25, command=registrar_horario)
    btn_registrar.pack(pady=10)

    tk.Label(frame, text="Se usará la fecha y hora actual de tu computadora.", font=("Arial", 10), bg="#FFDAB9", fg="#8B4513").pack(pady=(10,0))