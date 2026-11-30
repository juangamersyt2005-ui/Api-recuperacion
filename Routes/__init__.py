from Routes.clientes_bp import clientes_bp
from Routes.consultas_bp import consultas_bp
from Routes.detalle_repuestos_bp import detalle_repuestos_bp
from Routes.detalle_servicios_bp import detalle_servicios_bp
from Routes.documentacion import openapi_bp, swaggerui_bp
from Routes.mecanicos_bp import mecanicos_bp
from Routes.motocicletas_bp import motocicletas_bp
from Routes.ordenes_bp import ordenes_bp
from Routes.repuestos_bp import repuestos_bp
from Routes.servicios_bp import servicios_bp


def loadRoutes(app):
    rutas = (
        (clientes_bp, "/api/clientes"),
        (motocicletas_bp, "/api/motocicletas"),
        (mecanicos_bp, "/api/mecanicos"),
        (ordenes_bp, "/api/ordenes"),
        (servicios_bp, "/api/servicios"),
        (repuestos_bp, "/api/repuestos"),
        (detalle_servicios_bp, "/api/detalle_servicios"),
        (detalle_repuestos_bp, "/api/detalle_repuestos"),
        (consultas_bp, "/api/consultas"),
        (openapi_bp, None),
        (swaggerui_bp, None),
    )
    for blueprint, prefijo in rutas:
        if prefijo is None:
            app.register_blueprint(blueprint)
        else:
            app.register_blueprint(blueprint, url_prefix=prefijo)
