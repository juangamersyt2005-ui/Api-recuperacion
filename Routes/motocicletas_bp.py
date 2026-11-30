from Controllers.motocicletasController import motocicletasController
from Routes.recurso import crear_blueprint


motocicletas_bp = crear_blueprint("motocicletas_bp", motocicletasController)
