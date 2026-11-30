from Models.base import ModeloRecurso


class Servicio(ModeloRecurso):
    recurso = "servicios"
    tabla = "servicios"
    id = "id_servicio"
    campos = ("nombre", "descripcion", "precio", "activo")
    requeridos = ("nombre", "precio")
    tipos = {
        "nombre": "string", "descripcion": "string", "precio": "number",
        "activo": "boolean",
    }
