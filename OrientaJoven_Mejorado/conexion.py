
import mysql.connector
from mysql.connector import Error


def conectar():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",  # Contraseña de MySQL
            database="orientajoven",
            port=3306
        )

        if conexion.is_connected():
            return conexion

    except Error as e:
        print(f"Error de conexión: {e}")

    return None


def crear_tabla():
    conexion = conectar()

    if conexion:
        cursor = conexion.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL,
                correo VARCHAR(150) NOT NULL UNIQUE,
                password_hash VARCHAR(255) NOT NULL,
                fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conexion.commit()
        cursor.close()
        conexion.close()
