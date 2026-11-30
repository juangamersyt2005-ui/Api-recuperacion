from Models.base import ModeloRecurso


class DetalleRepuesto(ModeloRecurso):
    recurso = "detalle_repuestos"
    tabla = "detalle_repuestos"
    id = "id_detalle_repuesto"
    campos = ("id_orden", "id_repuesto", "cantidad", "precio_aplicado")
    requeridos = ("id_orden", "id_repuesto")
    tipos = {
        "id_orden": "integer", "id_repuesto": "integer",
        "cantidad": "integer", "precio_aplicado": "number",
    }
