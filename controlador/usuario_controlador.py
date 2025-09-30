from modelo.usuario_modelo import (
    obtener_usuarios_bd,
    agregar_usuario_bd,
    actualizar_usuario_bd,
    eliminar_usuario_bd,
    obtener_nombre_usuario_bd
)

def cargar_usuarios(tree):
    for row in tree.get_children():
        tree.delete(row)
    datos = obtener_usuarios_bd()
    for fila in datos:
        tree.insert("", "end", values=fila)

def agregar_usuario(usuario, contrasena, nombre, apellido, cedula, telefono, tree, entries):
    if not all([usuario, contrasena, nombre, apellido, cedula, telefono]):
        return False, "Completa todos los campos."
    if not cedula.isdigit():
        return False, "La cédula solo debe contener números."
    if not telefono.isdigit():
        return False, "El teléfono solo debe contener números."
    exito, error = agregar_usuario_bd(usuario, contrasena, nombre, apellido, cedula, telefono)
    if exito:
        cargar_usuarios(tree)
        for entry in entries:
            entry.delete(0, 'end')
        return True, "Usuario agregado correctamente."
    else:
        return False, error

def actualizar_usuario(id, usuario, contrasena, nombre, apellido, cedula, telefono, tree):
    if not all([id, usuario, contrasena, nombre, apellido, cedula, telefono]):
        return False, "Selecciona un usuario y completa todos los campos."
    if not cedula.isdigit():
        return False, "La cédula solo debe contener números."
    if not telefono.isdigit():
        return False, "El teléfono solo debe contener números."
    exito, error = actualizar_usuario_bd(id, usuario, contrasena, nombre, apellido, cedula, telefono)
    if exito:
        cargar_usuarios(tree)
        return True, "Usuario actualizado correctamente."
    else:
        return False, error

def eliminar_usuario(id, tree, entries):
    if not id:
        return False, "Selecciona un usuario para eliminar."
    exito, error = eliminar_usuario_bd(id)
    if exito:
        cargar_usuarios(tree)
        for entry in entries:
            entry.delete(0, 'end')
        return True, "Usuario eliminado correctamente."
    else:
        return False, error

def obtener_nombre_usuario(usuario):
    return obtener_nombre_usuario_bd(usuario)