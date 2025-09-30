import tkinter as tk
from tkinter import messagebox
from controlador.login_controlador import verificar_login, registrar_usuario_controlador
from vistas.admin_vista import mostrar_admin
from vistas.vista_principal import mostrar_usuario
import os

def registrar_usuario():
    def solo_alfanumerico(texto):
        return texto.isalnum() or texto == ""
    def solo_numeros(texto):
        return texto.isdigit() or texto == ""

    def guardar_usuario():
        usuario = entry_usuario.get()
        contrasena = entry_contrasena.get()
        nombre = entry_nombre.get()
        apellido = entry_apellido.get()
        cedula = entry_cedula.get()
        telefono = entry_telefono.get()

        exito, mensaje = registrar_usuario_controlador(usuario, contrasena, nombre, apellido, cedula, telefono)
        if exito:
            messagebox.showinfo("Éxito", mensaje)
            ventana_registro.destroy()
        else:
            messagebox.showerror("Error", mensaje)

    ventana_registro = tk.Toplevel()
    ventana_registro.title("Registrar Nuevo Empleado - Trileches Pastelería")
    ventana_registro.iconbitmap(os.path.join(os.path.dirname(__file__), "..", "img", "trileches logo.ico"))
    ventana_registro.resizable(False, False)
    ventana_registro.configure(bg="#FFF0F5")

    ventana_registro.update_idletasks()
    x = (ventana_registro.winfo_screenwidth() // 2) - (370 // 2)
    y = (ventana_registro.winfo_screenheight() // 2) - (420 // 2)
    ventana_registro.geometry(f"370x420+{x}+{y}")

    frame = tk.Frame(ventana_registro, padx=20, pady=20, bg="#FFDAB9", relief="groove", bd=2)
    frame.place(relx=0.5, rely=0.5, anchor="center")

    vcmd_alnum = ventana_registro.register(solo_alfanumerico)
    vcmd_num = ventana_registro.register(solo_numeros)

    tk.Label(frame, text="Registro de Empleado", font=("Arial", 18, "bold"), bg="#FFDAB9", fg="#8B4513").grid(row=1, column=0, columnspan=2, pady=(0,20))

    entry_usuario = tk.Entry(frame, width=28, font=("Arial", 12), validate="key", validatecommand=(vcmd_alnum, "%P"))
    entry_usuario.grid(row=2, column=1, pady=5)
    tk.Label(frame, text="Usuario:", font=("Arial", 12), bg="#FFDAB9").grid(row=2, column=0, sticky="w", pady=5)

    tk.Label(frame, text="Contraseña:", font=("Arial", 12), bg="#FFDAB9").grid(row=3, column=0, sticky="w", pady=5)
    entry_contrasena = tk.Entry(frame, show="*", width=28, font=("Arial", 12))
    entry_contrasena.grid(row=3, column=1, pady=5)

    tk.Label(frame, text="Nombre:", font=("Arial", 12), bg="#FFDAB9").grid(row=4, column=0, sticky="w", pady=5)
    entry_nombre = tk.Entry(frame, width=28, font=("Arial", 12), validate="key", validatecommand=(vcmd_alnum, "%P"))
    entry_nombre.grid(row=4, column=1, pady=5)

    tk.Label(frame, text="Apellido:", font=("Arial", 12),bg="#FFDAB9").grid(row=5, column=0, sticky="w", pady=5)
    entry_apellido = tk.Entry(frame, width=28, font=("Arial", 12), validate="key", validatecommand=(vcmd_alnum, "%P"))
    entry_apellido.grid(row=5, column=1, pady=5)

    tk.Label(frame, text="Cédula:", font=("Arial", 12), bg="#FFDAB9").grid(row=6, column=0, sticky="w", pady=5)
    entry_cedula = tk.Entry(frame, width=28, font=("Arial", 12), validate="key", validatecommand=(vcmd_num, "%P"))
    entry_cedula.grid(row=6, column=1, pady=5)

    tk.Label(frame, text="Teléfono:", font=("Arial", 12), bg="#FFDAB9").grid(row=7, column=0, sticky="w", pady=5)
    entry_telefono = tk.Entry(frame, width=28, font=("Arial", 12), validate="key", validatecommand=(vcmd_num, "%P"))
    entry_telefono.grid(row=7, column=1, pady=5)

    btn_registrar = tk.Button(frame, text="Registrar", command=guardar_usuario, width=20, font=("Arial", 12), bg="#FFB6C1", fg="#8B4513")
    btn_registrar.grid(row=8, column=0, columnspan=2, pady=25)

    tk.Label(frame, text="¿Necesitas ayuda? Contacta al administrador.", font=("Arial", 10), bg="#FFDAB9", fg="#8B4513").grid(row=9, column=0, columnspan=2, pady=(10,0))

def mostrar_login():
    def on_login():
        usuario = entry_usuario.get()
        contrasena = entry_contrasena.get()
        resultado = verificar_login(usuario, contrasena)
        if resultado == "admin":
            ventana.destroy()
            mostrar_admin(usuario)
        elif resultado == "usuario":
            ventana.destroy()
            mostrar_usuario(usuario)
        else:
            lbl_resultado.config(text="Usuario o contraseña incorrectos.", fg="red")

    ventana = tk.Tk()
    ventana.iconbitmap(os.path.join(os.path.dirname(__file__), "..", "img", "trileches logo.ico"))
    ventana.title("Ingreso - Trileches Pastelería")
    ventana.geometry("400x350")
    ventana.resizable(False, False)
    ventana.configure(bg="#FFF0F5")

    ventana.update_idletasks()
    x = (ventana.winfo_screenwidth() // 2) - (400 // 2)
    y = (ventana.winfo_screenheight() // 2) - (350 // 2)
    ventana.geometry(f"400x350+{x}+{y}")

    frame = tk.Frame(ventana, bg="#FFDAB9", padx=30, pady=30, relief="groove", bd=0)
    frame.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(frame, text="Bienvenido a Trileches Pastelería", font=("Arial", 16, "bold"), bg="#FFDAB9", fg="#8B4513").grid(row=1, column=0, columnspan=2, pady=(0, 15))

    tk.Label(frame, text="Usuario:", font=("Arial", 12), bg="#FFDAB9").grid(row=2, column=0, sticky="w", pady=5)
    entry_usuario = tk.Entry(frame, font=("Arial", 12), width=25)
    entry_usuario.grid(row=2, column=1, pady=5)

    tk.Label(frame, text="Contraseña:", font=("Arial", 12), bg="#FFDAB9").grid(row=3, column=0, sticky="w", pady=5)
    entry_contrasena = tk.Entry(frame, show="*", font=("Arial", 12), width=25)
    entry_contrasena.grid(row=3, column=1, pady=5)

    btn_login = tk.Button(frame, text="Ingresar", command=on_login, font=("Arial", 12), bg="#FFB6C1", fg="#8B4513", width=18)
    btn_login.grid(row=4, column=0, columnspan=2, pady=15)

    lbl_resultado = tk.Label(frame, text="", font=("Arial", 11), bg="#FFDAB9")
    lbl_resultado.grid(row=5, column=0, columnspan=2)

    btn_registrar = tk.Button(frame, text="Registrarse", command=registrar_usuario, font=("Arial", 11), bg="#FFB6C1", fg="#8B4513", width=18)
    btn_registrar.grid(row=6, column=0, columnspan=2, pady=10)

    tk.Label(frame, text="¿Olvidaste tu contraseña? Contacta al administrador.", font=("Arial", 9), bg="#FFDAB9", fg="#8B4513").grid(row=7, column=0, columnspan=2, pady=(10,0))

    ventana.mainloop()