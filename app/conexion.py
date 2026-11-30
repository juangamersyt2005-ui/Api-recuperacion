import pymysql
from pymysql.cursors import DictCursor

from app import configuracion


def obtener_conexion():
    """Abre una conexión MySQL con datos del archivo .env o del servicio."""
    opciones_ssl = None
    if configuracion.MYSQL_SSL_CA:
        opciones_ssl = {
            "ca": configuracion.MYSQL_SSL_CA,
            "check_hostname": True,
        }
    elif configuracion.MYSQL_HOST not in ("localhost", "127.0.0.1"):
        opciones_ssl = {"check_hostname": False}

    return pymysql.connect(
        host=configuracion.MYSQL_HOST,
        port=configuracion.MYSQL_PORT,
        user=configuracion.MYSQL_USUARIO,
        password=configuracion.MYSQL_CONTRASENA,
        database=configuracion.MYSQL_BASE_DATOS,
        charset="utf8mb4",
        cursorclass=DictCursor,
        connect_timeout=10,
        read_timeout=20,
        write_timeout=20,
        ssl=opciones_ssl,
    )
