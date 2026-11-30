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
        recursos = [
            "clientes",
            "motocicletas",
            "mecanicos",
            "ordenes",
            "servicios",
            "repuestos",
            "detalle_servicios",
            "detalle_repuestos",
        ]
        endpoints = [
            {"metodo": "GET", "ruta": "/", "descripcion": "Inicio y lista de endpoints"},
            {"metodo": "GET", "ruta": "/api/salud", "descripcion": "Probar la conexi?n con MySQL"},
        ]

        for recurso in recursos:
            endpoints.extend([
                {"metodo": "GET", "ruta": f"/api/{recurso}", "descripcion": f"Consultar todos los {recurso}"},
                {"metodo": "POST", "ruta": f"/api/{recurso}", "descripcion": f"Crear un registro de {recurso}"},
                {"metodo": "GET", "ruta": f"/api/{recurso}/{{registro_id}}", "descripcion": f"Consultar un registro de {recurso}"},
                {"metodo": "PUT", "ruta": f"/api/{recurso}/{{registro_id}}", "descripcion": f"Actualizar un registro de {recurso}"},
                {"metodo": "DELETE", "ruta": f"/api/{recurso}/{{registro_id}}", "descripcion": f"Eliminar un registro de {recurso}"},
            ])

        endpoints.extend([
            {"metodo": "GET", "ruta": "/api/consultas/motocicletas/{motocicleta_id}/historial", "descripcion": "Historial de una motocicleta"},
            {"metodo": "GET", "ruta": "/api/consultas/clientes/{cliente_id}/historial", "descripcion": "Historial de un cliente"},
            {"metodo": "GET", "ruta": "/api/consultas/ordenes/pendientes", "descripcion": "?rdenes pendientes"},
            {"metodo": "GET", "ruta": "/api/consultas/servicios/periodo?desde=AAAA-MM-DD&hasta=AAAA-MM-DD", "descripcion": "Servicios realizados en un per?odo"},
            {"metodo": "GET", "ruta": "/api/consultas/ordenes/{orden_id}/repuestos", "descripcion": "Repuestos de una orden"},
            {"metodo": "GET", "ruta": "/api/consultas/mecanicos/ordenes", "descripcion": "?rdenes de los mec?nicos"},
            {"metodo": "GET", "ruta": "/api/consultas/ordenes/{orden_id}/costo", "descripcion": "Costo total de una orden"},
            {"metodo": "GET", "ruta": "/api/consultas/motocicletas/pendientes", "descripcion": "Motocicletas con ?rdenes pendientes"},
            {"metodo": "GET", "ruta": "/api/consultas/ordenes/{orden_id}/detalle", "descripcion": "Detalle completo de una orden"},
            {"metodo": "GET", "ruta": "/openapi.json", "descripcion": "Documento OpenAPI"},
            {"metodo": "GET", "ruta": "/docs/", "descripcion": "Interfaz Swagger"},
        ])

        return jsonify(
            mensaje="API del Taller de Motocicletas",
            documentacion="/docs/",
            salud="/api/salud",
            endpoints=endpoints,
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
