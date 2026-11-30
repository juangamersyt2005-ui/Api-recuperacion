from Models.base import ModeloRecurso


class Orden(ModeloRecurso):
    recurso = "ordenes"
    tabla = "ordenes_trabajo"
    id = "id_orden"
    campos = (
        "id_motocicleta", "id_mecanico", "fecha_ingreso", "fecha_cierre",
        "descripcion_problema", "estado", "observaciones",
    )
    requeridos = ("id_motocicleta", "descripcion_problema")
    tipos = {
        "id_motocicleta": "integer", "id_mecanico": "integer",
        "fecha_ingreso": "string", "fecha_cierre": "string",
        "descripcion_problema": "string", "estado": "string",
        "observaciones": "string",
    }
