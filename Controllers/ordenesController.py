from Controllers.recursoController import recursoController
from Services.ordenesService import ordenesService


class ordenesController(recursoController):
    servicio = ordenesService
