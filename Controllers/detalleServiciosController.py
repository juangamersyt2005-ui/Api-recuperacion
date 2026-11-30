from Controllers.recursoController import recursoController
from Services.detalleServiciosService import detalleServiciosService


class detalleServiciosController(recursoController):
    servicio = detalleServiciosService
