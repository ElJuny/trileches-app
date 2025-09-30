from datetime import datetime
from modelo.horario_modelo import (
    obtener_id_usuario_bd,
    obtener_horarios_usuario_bd,
    cantidad_salidas_hoy_bd,
    registrar_salida_bd
)

def obtener_id_usuario(usuario):
    return obtener_id_usuario_bd(usuario)

def cargar_horarios_usuario(tree, id_usuario):
    for row in tree.get_children():
        tree.delete(row)
    datos = obtener_horarios_usuario_bd(id_usuario)
    for fila in datos:
        tree.insert("", "end", values=fila)

def puede_registrar_salida_hoy(id_usuario):
    cantidad = cantidad_salidas_hoy_bd(id_usuario)
    return cantidad < 2

def registrar_salida_usuario(tree, item_id, id_usuario):
    valores = tree.item(item_id, "values")
    idhorarios = valores[0]
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    resultado = registrar_salida_bd(idhorarios, fecha_hora)
    if isinstance(resultado, Exception):
        return False, f"No se pudo registrar el horario de salida:\n{resultado}"
    elif resultado == 0:
        return False, "No se pudo registrar la salida."
    else:
        return True, f"Horario de salida registrado:\n{fecha_hora}"