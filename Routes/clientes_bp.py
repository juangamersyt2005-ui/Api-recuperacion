from Controllers.clientesController import clientesController
from Routes.recurso import crear_blueprint


clientes_bp = crear_blueprint("clientes_bp", clientesController)
