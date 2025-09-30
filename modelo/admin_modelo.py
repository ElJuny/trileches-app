from modelo.conexion import conectar

def obtener_usuario_admin_bd(usuario):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT usuario FROM admin WHERE usuario = %s", (usuario,))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    if resultado:
        return resultado[0]
    return "Desconocido"