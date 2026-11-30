from Controllers.repuestosController import repuestosController
from Routes.recurso import crear_blueprint


repuestos_bp = crear_blueprint("repuestos_bp", repuestosController)
