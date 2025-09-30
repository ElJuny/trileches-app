from modelo.horario_modelo import (
    obtener_horarios_bd,
    eliminar_horario_bd,
    obtener_horarios_para_exportar_bd
)
from datetime import datetime
import os
from openpyxl import Workbook

def cargar_horarios(tree):
    for row in tree.get_children():
        tree.delete(row)
    datos = obtener_horarios_bd()
    for fila in datos:
        tree.insert("", "end", values=fila)

def eliminar_horario(id_horario, tree, entry_ingreso=None, entry_salida=None, messagebox=None):
    respuesta = messagebox.askyesno("Eliminar", f"¿Desea eliminar el horario con ID: {id_horario}?")
    if respuesta:
        exito = eliminar_horario_bd(id_horario)
        if exito:
            cargar_horarios(tree)
            # Solo intenta cambiar el estado si los widgets existen
            if entry_ingreso is not None:
                entry_ingreso.config(state="normal")
                entry_ingreso.delete(0, "end")
                entry_ingreso.config(state="readonly")
            if entry_salida is not None:
                entry_salida.config(state="normal")
                entry_salida.delete(0, "end")
                entry_salida.config(state="readonly")
            messagebox.showinfo("Eliminado", "Horario eliminado correctamente.")
        else:
            messagebox.showerror("Error", "No se pudo eliminar el horario.")

def exportar_horarios_excel(messagebox, __file__):
    datos = obtener_horarios_para_exportar_bd()
    carpeta_raiz = os.path.dirname(os.path.dirname(__file__))
    carpeta_export = os.path.join(carpeta_raiz, "exportaciones")
    os.makedirs(carpeta_export, exist_ok=True)

    fecha_actual = datetime.now().strftime("%Y-%m-%d")
    archivo = os.path.join(carpeta_export, f"horarios_{fecha_actual}.xlsx")

    wb = Workbook()
    ws = wb.active
    ws.title = "Horarios"
    ws.append(["ID Horario", "Horario de Entrada", "Horario de Salida", "ID Usuario"])
    for fila in datos:
        ws.append(fila)
    wb.save(archivo)
    messagebox.showinfo("Exportación exitosa", f"Archivo exportado en:\n{archivo}")