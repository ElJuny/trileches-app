from modelo.conexion import obtener_validacion_admin
from modelo.usuario_modelo import registrar_usuario_bd, verificar_login_bd

def registrar_usuario_controlador(usuario, contrasena, nombre, apellido, cedula, telefono):
    if not (usuario and contrasena and nombre and apellido and cedula and telefono):
        return False, "Completa todos los campos."
    if not cedula.isdigit():
        return False, "La cédula solo debe contener números."
    if not telefono.isdigit():
        return False, "El teléfono solo debe contener números."
    exito, error = registrar_usuario_bd(usuario, contrasena, nombre, apellido, cedula, telefono)
    if exito:
        return True, "Usuario registrado correctamente."
    else:
        return False, error

def verificar_login(usuario, contrasena):
    validacion = obtener_validacion_admin(usuario, contrasena)
    if validacion == 1:
        return "admin"
    elif verificar_login_bd(usuario, contrasena):
        return "usuario"
    else:
        return None