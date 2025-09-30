from datetime import datetime
from modelo.horario_entrada_modelo import (
    obtener_id_usuario_bd,
    obtener_horarios_usuario_bd,
    cantidad_entradas_hoy_bd,
    registrar_entrada_bd,
    actualizar_entrada_bd
)

def obtener_id_usuario(usuario):
    return obtener_id_usuario_bd(usuario)

def cargar_horarios(tree, id_usuario):
    for row in tree.get_children():
        tree.delete(row)
    datos = obtener_horarios_usuario_bd(id_usuario)
    for fila in datos:
        tree.insert("", "end", values=fila)

def puede_registrar_hoy(id_usuario):
    cantidad = cantidad_entradas_hoy_bd(id_usuario)
    return cantidad < 2

def registrar_horario_entrada(id_usuario):
    if not puede_registrar_hoy(id_usuario):
        return False, "Solo puedes registrar el horario de entrada dos veces por día."
    horario_ing = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    exito, resultado = registrar_entrada_bd(horario_ing, id_usuario)
    if exito:
        return True, f"Horario de entrada registrado: {resultado}"
    else:
        return False, resultado

def registrar_entrada(idhorarios, horario_ing):
    exito = actualizar_entrada_bd(horario_ing, idhorarios)
    return exito