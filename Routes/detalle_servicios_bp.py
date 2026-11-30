from Controllers.detalleServiciosController import detalleServiciosController
from Routes.recurso import crear_blueprint


detalle_servicios_bp = crear_blueprint(
    "detalle_servicios_bp", detalleServiciosController
)
