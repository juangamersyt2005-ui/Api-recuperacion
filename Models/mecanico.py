from Models.base import ModeloRecurso


class Mecanico(ModeloRecurso):
    recurso = "mecanicos"
    tabla = "mecanicos"
    id = "id_mecanico"
    campos = ("nombre", "documento", "telefono", "especialidad", "activo")
    requeridos = ("nombre", "documento")
    tipos = {
        "nombre": "string", "documento": "string", "telefono": "string",
        "especialidad": "string", "activo": "boolean",
    }
