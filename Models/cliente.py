from Models.base import ModeloRecurso


class Cliente(ModeloRecurso):
    recurso = "clientes"
    tabla = "clientes"
    id = "id_cliente"
    campos = ("nombre", "documento", "telefono", "correo", "direccion", "fecha_registro")
    requeridos = ("nombre", "documento")
    tipos = {
        "nombre": "string", "documento": "string", "telefono": "string",
        "correo": "string", "direccion": "string", "fecha_registro": "string",
    }
