from Models.base import ModeloRecurso


class Repuesto(ModeloRecurso):
    recurso = "repuestos"
    tabla = "repuestos"
    id = "id_repuesto"
    campos = ("codigo", "nombre", "descripcion", "stock", "precio_unitario")
    requeridos = ("codigo", "nombre", "stock", "precio_unitario")
    tipos = {
        "codigo": "string", "nombre": "string", "descripcion": "string",
        "stock": "integer", "precio_unitario": "number",
    }
