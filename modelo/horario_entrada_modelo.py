from datetime import datetime
from modelo.conexion import conectar

def obtener_id_usuario_bd(usuario):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT ID FROM usuario WHERE usuario = %s", (usuario,))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    return resultado[0] if resultado else None

def obtener_horarios_usuario_bd(id_usuario):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT idhorarios, horario_ing, horario_sal, ID FROM horario WHERE ID = %s",
        (id_usuario,)
    )
    datos = cursor.fetchall()
    cursor.close()
    conn.close()
    return datos

def cantidad_entradas_hoy_bd(id_usuario):
    hoy = datetime.now().strftime("%Y-%m-%d")
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT COUNT(*) FROM horario WHERE ID = %s AND DATE(horario_ing) = %s",
        (id_usuario, hoy)
    )
    cantidad = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return cantidad

def registrar_entrada_bd(horario_ing, id_usuario):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO horario (horario_ing, ID) VALUES (%s, %s)",
            (horario_ing, id_usuario)
        )
        conn.commit()
        return True, horario_ing
    except Exception as e:
        return False, str(e)
    finally:
        cursor.close()
        conn.close()

def actualizar_entrada_bd(horario_ing, idhorarios):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "UPDATE horario SET horario_ing = %s WHERE idhorarios = %s",
            (horario_ing, idhorarios)
        )
        conn.commit()
        return True
    except Exception as e:
        return False
    finally:
        cursor.close()
        conn.close()