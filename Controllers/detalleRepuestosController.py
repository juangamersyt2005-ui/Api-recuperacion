from Controllers.recursoController import recursoController
from Services.detalleRepuestosService import detalleRepuestosService


class detalleRepuestosController(recursoController):
    servicio = detalleRepuestosService
