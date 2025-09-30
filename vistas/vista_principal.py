import tkinter as tk
from PIL import Image, ImageTk
from vistas.registro_horario_vista import mostrar_registro_horario
from vistas.registro_salida_vista import mostrar_registro_salida
from controlador.usuario_controlador import obtener_nombre_usuario
import os

def mostrar_usuario(usuario):
    ventana = tk.Tk()
    ventana.title("Panel Principal - Trileches Pastelería")
    ventana.geometry("600x420")
    ventana.iconbitmap(os.path.join(os.path.dirname(__file__), "..", "img", "trileches logo.ico"))
    ventana.resizable(False, False)
    ventana.configure(bg="#FFF0F5")  # Fondo pastel

    frame = tk.Frame(ventana, bg="#FFDAB9", padx=10, pady=10, relief="groove", bd=0)
    frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

    ventana.grid_rowconfigure(0, weight=1)
    ventana.grid_columnconfigure(0, weight=1)
    for i in range(7):
        frame.grid_rowconfigure(i, weight=1)
    for j in range(2):
         frame.grid_columnconfigure(j, weight=1)

    # Logo y nombre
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
        lbl_img = tk.Label(perfil_frame, text="", font=("Arial", 22), bg="#FFDAB9")
        lbl_img.pack(side="left", padx=(0,8))

    nombre_usuario = obtener_nombre_usuario(usuario)
    lbl_perfil = tk.Label(perfil_frame, text=f"Empleado: {nombre_usuario}", font=("Arial", 17, "bold"), bg="#FFDAB9", fg="#8B4513")
    lbl_perfil.pack(side="left")

    def cerrar_sesion():
        ventana.destroy()
        from vistas.login_vista import mostrar_login
        mostrar_login()

    btn_cerrar = tk.Button(perfil_frame, text="Cerrar Sesión", font=("Arial", 12), bg="#8B4513", fg="white", command=cerrar_sesion)
    btn_cerrar.pack(side="left", padx=(12,0))

    # Botones principales
    btn_registro_horario = tk.Button(frame, text="Registrar Entrada", font=("Arial", 15), bg="#FFB6C1", fg="#8B4513", command=lambda: mostrar_registro_horario(usuario))
    btn_registro_horario.grid(row=2, column=0, columnspan=2, pady=8, sticky="nsew")

    btn_registro_salida = tk.Button(frame, text="Registrar Salida", font=("Arial", 15), bg="#FFB6C1", fg="#8B4513", command=lambda: mostrar_registro_salida(usuario))
    btn_registro_salida.grid(row=3, column=0, columnspan=2, pady=8, sticky="nsew")

    tk.Label(frame, text="¿Necesitas ayuda? Contacta al administrador.", font=("Arial", 9), bg="#FFDAB9", fg="#8B4513").grid(row=6, column=0, columnspan=2, pady=(10,0), sticky="nsew")

    ventana.mainloop()