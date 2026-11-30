from Controllers.ordenesController import ordenesController
from Routes.recurso import crear_blueprint


ordenes_bp = crear_blueprint("ordenes_bp", ordenesController)
