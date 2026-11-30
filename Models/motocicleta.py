from Models.base import ModeloRecurso


class Motocicleta(ModeloRecurso):
    recurso = "motocicletas"
    tabla = "motocicletas"
    id = "id_motocicleta"
    campos = (
        "id_cliente", "placa", "marca", "modelo", "anio", "cilindraje",
        "kilometraje",
    )
    requeridos = ("id_cliente", "placa", "marca", "modelo")
    tipos = {
        "id_cliente": "integer", "placa": "string", "marca": "string",
        "modelo": "string", "anio": "integer", "cilindraje": "integer",
        "kilometraje": "integer",
    }
