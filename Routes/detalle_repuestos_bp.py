from Controllers.detalleRepuestosController import detalleRepuestosController
from Routes.recurso import crear_blueprint


detalle_repuestos_bp = crear_blueprint(
    "detalle_repuestos_bp", detalleRepuestosController
)
