
import hashlib
import hmac
import secrets

from conexion import conectar


def generar_hash(password):
    salt = secrets.token_hex(16)

    clave = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        600000
    )

    return salt + ":" + clave.hex()


def verificar_password(password, password_hash):
    try:
        salt, hash_guardado = password_hash.split(":")

        clave = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            600000
        )

        return hmac.compare_digest(
            clave.hex(),
            hash_guardado
        )

    except (ValueError, TypeError):
        return False


def registrar_usuario(nombre, correo, password):
    conexion = conectar()

    if conexion is None:
        return False, "No hay conexión con MySQL."

    try:
        cursor = conexion.cursor()

        password_hash = generar_hash(password)

        sql = """
            INSERT INTO usuarios (nombre, correo, password_hash)
            VALUES (%s, %s, %s)
        """

        cursor.execute(sql, (nombre, correo, password_hash))
        conexion.commit()

        return True, "Cuenta creada correctamente."

    except Exception as e:
        if conexion:
            conexion.rollback()

        if "1062" in str(e):
            return False, "Este correo ya está registrado."

        return False, f"Error al registrar: {e}"

    finally:
        if conexion and conexion.is_connected():
            cursor.close()
            conexion.close()


def iniciar_sesion(correo, password):
    conexion = conectar()

    if conexion is None:
        return None

    try:
        cursor = conexion.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM usuarios WHERE correo = %s",
            (correo,)
        )

        usuario = cursor.fetchone()

        if usuario and verificar_password(
            password,
            usuario["password_hash"]
        ):
            return {
                "id": usuario["id"],
                "nombre": usuario["nombre"],
                "correo": usuario["correo"]
            }

        return None

    finally:
        if conexion and conexion.is_connected():
            cursor.close()
            conexion.close()
