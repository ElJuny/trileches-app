from modelo.admin_modelo import obtener_usuario_admin_bd
from modelo.horario_modelo import (
    obtener_horarios_para_exportar_bd,
    eliminar_todos_horarios_bd,
    importar_horarios_bd
)
from modelo.usuario_modelo import obtener_nombre_por_id_bd
from datetime import datetime
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

def obtener_usuario_admin(usuario):
    return obtener_usuario_admin_bd(usuario)

def exportar_horarios_pdf(messagebox, __file__):
    datos = obtener_horarios_para_exportar_bd()
    carpeta_raiz = os.path.dirname(os.path.dirname(__file__))
    carpeta_export = os.path.join(carpeta_raiz, "exportaciones")
    os.makedirs(carpeta_export, exist_ok=True)

    fecha_actual = datetime.now().strftime("%Y-%m-%d")
    base_nombre = f"horarios_{fecha_actual}"
    archivo = os.path.join(carpeta_export, f"{base_nombre}.pdf")

    contador = 1
    while os.path.exists(archivo):
        archivo = os.path.join(carpeta_export, f"{base_nombre}({contador}).pdf")
        contador += 1

    c = canvas.Canvas(archivo, pagesize=letter)
    width, height = letter

    logo_path = os.path.join(os.path.dirname(__file__), "..", "img", "logo_trileches.jpg")
    titulo = "Reporte semanal de Trileches"
    direccion = "Carrera 19 Entre Calles 11 y 12 Barrio Obrero Casa N 11-45, San Cristóbal, Estado Táchira"
    row_height = 22
    col_widths = [160, 160, 140]
    headers = ["Fecha de entrada", "Fecha de salida", "Usuario (ID)"]
    max_filas_por_pagina = 26

    def formatear_fecha(fecha_str):
        try:
            dt = datetime.strptime(str(fecha_str), "%Y-%m-%d %H:%M:%S")
            return dt.strftime("%d-%m-%Y %H:%M:%S")
        except Exception:
            return str(fecha_str) if fecha_str else ""

    total_filas = len(datos)
    paginas = (total_filas // max_filas_por_pagina) + (1 if total_filas % max_filas_por_pagina != 0 else 0)

    for pagina in range(paginas):
        # --- Título y logo ---
        logo_y = height - 70
        logo_x = 50
        titulo_x = logo_x + 80
        if os.path.exists(logo_path):
            c.drawImage(ImageReader(logo_path), logo_x, logo_y - 40, width=60, height=60, mask='auto')
        c.setFont("Helvetica-Bold", 16)
        c.drawString(titulo_x, logo_y, titulo)
        c.setFont("Helvetica", 12)
        c.drawString(titulo_x - 20, logo_y - 25, direccion)

        # --- Tabla ---
        y_start = logo_y - 60
        x = 50
        y = y_start
        c.setFont("Helvetica-Bold", 11)
        for i, header in enumerate(headers):
            c.drawString(x, y, header)
            x += col_widths[i]

        x = 50
        y_tabla_top = y - 5
        filas_en_esta_pagina = min(max_filas_por_pagina, total_filas - pagina * max_filas_por_pagina)
        y_tabla_bottom = y_tabla_top - row_height * filas_en_esta_pagina

        c.setLineWidth(1)
        c.rect(x, y_tabla_bottom, sum(col_widths), row_height * filas_en_esta_pagina, stroke=1, fill=0)

        for i in range(filas_en_esta_pagina + 1):
            c.line(x, y_tabla_top - i * row_height, x + sum(col_widths), y_tabla_top - i * row_height)

        x_pos = x
        for w in col_widths:
            c.line(x_pos, y_tabla_top, x_pos, y_tabla_bottom)
            x_pos += w
        c.line(x_pos, y_tabla_top, x_pos, y_tabla_bottom)

        # --- Rellenar la tabla con los datos del sistema ---
        c.setFont("Helvetica", 10)
        for i in range(filas_en_esta_pagina):
            idx = pagina * max_filas_por_pagina + i
            if idx < len(datos):
                fila = datos[idx]
                horario_ing = fila[1]
                horario_sal = fila[2]
                id_usuario = fila[3]
                nombre_usuario = obtener_nombre_por_id_bd(id_usuario)
                usuario_texto = f"{nombre_usuario} ({id_usuario})"
                fecha_entrada = formatear_fecha(horario_ing)
                fecha_salida = formatear_fecha(horario_sal)

                x_cell = 55
                y_cell = y_tabla_top - (i+1)*row_height + 6
                c.drawString(x_cell, y_cell, fecha_entrada)
                x_cell += col_widths[0]
                c.drawString(x_cell, y_cell, fecha_salida)
                x_cell += col_widths[1]
                c.drawString(x_cell, y_cell, usuario_texto)
            else:
                x_cell = 55
                y_cell = y_tabla_top - (i+1)*row_height + 6
                c.drawString(x_cell, y_cell, "")
                x_cell += col_widths[0]
                c.drawString(x_cell, y_cell, "")
                x_cell += col_widths[1]
                c.drawString(x_cell, y_cell, "")

        # --- Firma del dueño al fondo ---
        c.setFont("Helvetica", 12)
        c.drawString(50, 60, "Firma del dueño: ____________________________________________")

        if pagina < paginas - 1:
            c.showPage()  # Nueva página

    c.save()
    messagebox.showinfo("Exportación exitosa", f"Archivo PDF exportado en:\n{archivo}")
    return archivo

def resetear_horarios(messagebox, __file__):
    eliminar_todos_horarios_bd()
    messagebox.showinfo("Reset", "Todos los registros han sido eliminados.")