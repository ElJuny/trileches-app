import mysql.connector

def probar_conexion():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="trileches"
        )
        if conn.is_connected():
            print("Conexión exitosa a la base de datos MySQL.")
        else:
            print("No se pudo conectar a la base de datos.")
        conn.close()
    except mysql.connector.Error as err:
        print(f"Error al conectar: {err}")

if __name__ == "__main__":
    probar_conexion()