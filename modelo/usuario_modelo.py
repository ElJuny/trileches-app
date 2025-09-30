from modelo.conexion import conectar

def obtener_nombre_usuario_bd(usuario):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT usuario FROM usuario WHERE usuario = %s", (usuario,))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    if resultado:
        return resultado[0]
    return "Desconocido"

def obtener_usuarios_bd():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT ID, usuario, contrasena, nombre, apellido, cedula, telefono FROM usuario")
    datos = cursor.fetchall()
    cursor.close()
    conn.close()
    return datos

def registrar_usuario_bd(usuario, contrasena, nombre, apellido, cedula, telefono):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO usuario (usuario, contrasena, nombre, apellido, cedula, telefono) VALUES (%s, %s, %s, %s, %s, %s)",
            (usuario, contrasena, nombre, apellido, cedula, telefono)
        )
        conn.commit()
        return True, None
    except Exception as e:
        return False, str(e)
    finally:
        cursor.close()
        conn.close()

def agregar_usuario_bd(usuario, contrasena, nombre, apellido, cedula, telefono):
    from modelo.conexion import conectar
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO usuario (usuario, contrasena, nombre, apellido, cedula, telefono) VALUES (%s, %s, %s, %s, %s, %s)",
            (usuario, contrasena, nombre, apellido, cedula, telefono)
        )
        conn.commit()
        return True, None
    except Exception as e:
        return False, str(e)
    finally:
        cursor.close()
        conn.close()

def actualizar_usuario_bd(id, usuario, contrasena, nombre, apellido, cedula, telefono):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "UPDATE usuario SET usuario=%s, contrasena=%s, nombre=%s, apellido=%s, cedula=%s, telefono=%s WHERE ID=%s",
            (usuario, contrasena, nombre, apellido, cedula, telefono, id)
        )
        conn.commit()
        return True, None
    except Exception as e:
        return False, str(e)
    finally:
        cursor.close()
        conn.close()

def eliminar_usuario_bd(id):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM usuario WHERE ID=%s", (id,))
        conn.commit()
        return True, None
    except Exception as e:
        return False, str(e)
    finally:
        cursor.close()
        conn.close()

def verificar_login_bd(usuario, contrasena):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT usuario FROM admin WHERE usuario = %s AND contrasena = %s", (usuario, contrasena))
    if cursor.fetchone():
        cursor.close()
        conn.close()
        return "admin"
    cursor.execute("SELECT usuario FROM usuario WHERE usuario = %s AND contrasena = %s", (usuario, contrasena))
    if cursor.fetchone():
        cursor.close()
        conn.close()
        return "usuario"
    cursor.close()
    conn.close()
    return None

def obtener_nombre_por_id_bd(id_usuario):
    from modelo.conexion import conectar
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT nombre FROM usuario WHERE ID = %s", (id_usuario,))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    return resultado[0] if resultado else "Desconocido"