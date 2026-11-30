from Models.base import ModeloRecurso


class DetalleServicio(ModeloRecurso):
    recurso = "detalle_servicios"
    tabla = "detalle_servicios"
    id = "id_detalle_servicio"
    campos = ("id_orden", "id_servicio", "cantidad", "precio_aplicado")
    requeridos = ("id_orden", "id_servicio")
    tipos = {
        "id_orden": "integer", "id_servicio": "integer",
        "cantidad": "integer", "precio_aplicado": "number",
    }
