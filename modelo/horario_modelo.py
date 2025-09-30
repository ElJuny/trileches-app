from modelo.conexion import conectar
from datetime import datetime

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
    cursor.execute("SELECT idhorarios, horario_ing, horario_sal, ID FROM horario WHERE ID = %s", (id_usuario,))
    datos = cursor.fetchall()
    cursor.close()
    conn.close()
    return datos

def cantidad_salidas_hoy_bd(id_usuario):
    hoy = datetime.now().strftime("%Y-%m-%d")
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT COUNT(*) FROM horario WHERE ID = %s AND DATE(horario_sal) = %s",
        (id_usuario, hoy)
    )
    cantidad = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return cantidad

def registrar_salida_bd(idhorarios, fecha_hora):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE horario SET horario_sal = %s WHERE idhorarios = %s", (fecha_hora, idhorarios))
        rowcount = cursor.rowcount
        conn.commit()
        return rowcount
    except Exception as e:
        return e
    finally:
        cursor.close()
        conn.close()

def obtener_horarios_bd():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT h.idhorarios, h.horario_ing, h.horario_sal, u.usuario
        FROM horario h
        JOIN usuario u ON h.ID = u.ID
    """)
    datos = cursor.fetchall()
    cursor.close()
    conn.close()
    return datos

def eliminar_horario_bd(idhorarios):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM horario WHERE idhorarios = %s", (idhorarios,))
        conn.commit()
        return True
    except Exception as e:
        return False
    finally:
        cursor.close()
        conn.close()

def obtener_horarios_para_exportar_bd():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT idhorarios, horario_ing, horario_sal, ID FROM horario")
    datos = cursor.fetchall()
    cursor.close()
    conn.close()
    return datos

def eliminar_todos_horarios_bd():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM horario")
    conn.commit()
    cursor.close()
    conn.close()

def importar_horarios_bd(datos):
    conn = conectar()
    cursor = conn.cursor()
    for row in datos:
        idhorarios, horario_ing, horario_sal, ID = row
        cursor.execute(
            "INSERT INTO horario (idhorarios, horario_ing, horario_sal, ID) VALUES (%s, %s, %s, %s)",
            (idhorarios, horario_ing, horario_sal, ID)
        )
    conn.commit()
    cursor.close()
    conn.close()