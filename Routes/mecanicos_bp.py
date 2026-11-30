from Controllers.mecanicosController import mecanicosController
from Routes.recurso import crear_blueprint


mecanicos_bp = crear_blueprint("mecanicos_bp", mecanicosController)
