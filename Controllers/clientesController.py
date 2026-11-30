from Controllers.recursoController import recursoController
from Services.clientesService import clientesService


class clientesController(recursoController):
    servicio = clientesService
