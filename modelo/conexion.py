import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="trileches"
    )

def obtener_validacion_admin(usuario, contrasena):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT validacion FROM admin WHERE usuario = %s AND contrasena = %s",
        (usuario, contrasena)
    )
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    return resultado[0] if resultado else None

def verificar_usuario(usuario, contrasena):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM usuario WHERE usuario = %s AND contrasena = %s",
        (usuario, contrasena)
    )
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    return resultado is not None