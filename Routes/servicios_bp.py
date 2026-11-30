from Controllers.serviciosController import serviciosController
from Routes.recurso import crear_blueprint


servicios_bp = crear_blueprint("servicios_bp", serviciosController)
