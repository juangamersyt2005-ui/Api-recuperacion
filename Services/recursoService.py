from Models import MODELOS
from Services import negocioService


class recursoService:
    """Operaciones CRUD comunes que conserva cada servicio del taller."""

    recurso = None

    @classmethod
    def show(cls):
        modelo = MODELOS[cls.recurso]
        return [
            modelo.desde_registro(registro).to_dict()
            for registro in negocioService.listar(cls.recurso)
        ]

    @classmethod
    def get(cls, registro_id):
        modelo = MODELOS[cls.recurso]
        registro = negocioService.obtener(cls.recurso, registro_id)
        return modelo.desde_registro(registro).to_dict()

    @classmethod
    def add(cls, datos):
        modelo = MODELOS[cls.recurso]
        registro = negocioService.crear(cls.recurso, datos)
        return modelo.desde_registro(registro).to_dict()

    @classmethod
    def update(cls, registro_id, datos):
        modelo = MODELOS[cls.recurso]
        registro = negocioService.actualizar(cls.recurso, registro_id, datos)
        return modelo.desde_registro(registro).to_dict()

    @classmethod
    def delete(cls, registro_id):
        return negocioService.eliminar(cls.recurso, registro_id)
