from flask import Flask, jsonify
from flask_cors import CORS
from pymysql.err import IntegrityError
from werkzeug.exceptions import HTTPException

from app.errores import ErrorApi
from Config import Config
from Routes import loadRoutes


def crear_aplicacion():
    aplicacion = Flask(__name__)
    aplicacion.config.from_object(Config)
    CORS(aplicacion)
    loadRoutes(aplicacion)

    @aplicacion.get("/")
    def inicio():
        return jsonify(
            mensaje="API del Taller de Motocicletas",
            documentacion="/docs",
            salud="/api/salud",
        )

    @aplicacion.get("/api/salud")
    def salud():
        from app.conexion import obtener_conexion

        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute("SELECT 1 AS conexion")
                resultado = cursor.fetchone()
        return jsonify(estado="correcto", base_de_datos=resultado["conexion"])

    @aplicacion.errorhandler(ErrorApi)
    def manejar_error_api(error):
        return jsonify(error=error.mensaje), error.codigo

    @aplicacion.errorhandler(IntegrityError)
    def manejar_integridad(error):
        return jsonify(
            error=(
                "No se pudo guardar porque el dato ya existe o tiene registros "
                "relacionados."
            )
        ), 409

    @aplicacion.errorhandler(HTTPException)
    def manejar_http(error):
        return jsonify(error=error.description), error.code

    @aplicacion.errorhandler(Exception)
    def manejar_error_general(error):
        aplicacion.logger.exception("Error inesperado en la API")
        return jsonify(error="Ocurrió un error interno. Revisa datos y conexión."), 500

    return aplicacion
