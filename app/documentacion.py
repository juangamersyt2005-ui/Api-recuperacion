from app.recursos import RECURSOS


def _respuesta(descripcion, esquema=None):
    respuesta = {"description": descripcion}
    if esquema:
        respuesta["content"] = {
            "application/json": {"schema": {"$ref": esquema}}
        }
    return respuesta


def _respuesta_lista(nombre_esquema):
    return {
        "description": "Lista de registros.",
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "properties": {
                        "datos": {
                            "type": "array",
                            "items": {"$ref": f"#/components/schemas/{nombre_esquema}"},
                        }
                    },
                    "required": ["datos"],
                }
            }
        },
    }


def _respuesta_registro(descripcion, nombre_esquema):
    return {
        "description": descripcion,
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "properties": {
                        "mensaje": {"type": "string"},
                        "datos": {"$ref": f"#/components/schemas/{nombre_esquema}"},
                    },
                    "required": ["datos"],
                }
            }
        },
    }


def crear_documentacion():
    """Genera el documento OpenAPI a partir de las rutas y sus campos."""
    rutas = {
        "/": {
            "get": {
                "summary": "Información de la API",
                "responses": {
                    "200": {
                        "description": "La API está disponible.",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "mensaje": {"type": "string"},
                                        "documentacion": {"type": "string"},
                                        "salud": {"type": "string"},
                                        "endpoints": {
                                            "type": "array",
                                            "items": {
                                                "type": "object",
                                                "properties": {
                                                    "metodo": {"type": "string"},
                                                    "ruta": {"type": "string"},
                                                    "descripcion": {"type": "string"},
                                                },
                                                "required": ["metodo", "ruta", "descripcion"],
                                            },
                                        },
                                    },
                                }
                            }
                        },
                    }
                },
            }
        },
        "/api/salud": {
            "get": {
                "summary": "Revisar la conexión con MySQL",
                "responses": {
                    "200": {
                        "description": "La API y la base de datos responden.",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "estado": {"type": "string"},
                                        "base_de_datos": {"type": "integer"},
                                    },
                                }
                            }
                        },
                    },
                    "500": _respuesta(
                        "No fue posible conectarse con MySQL.",
                        "#/components/schemas/Error",
                    ),
                },
            }
        },
    }
    esquemas = {}
    esquemas["Error"] = {
        "type": "object",
        "properties": {"error": {"type": "string"}},
        "required": ["error"],
    }
    esquemas["CostoOrden"] = {
        "type": "object",
        "properties": {
            "id_orden": {"type": "integer"},
            "total_servicios": {"type": "number"},
            "total_repuestos": {"type": "number"},
            "costo_total": {"type": "number"},
        },
    }
    esquemas["DetalleOrden"] = {
        "type": "object",
        "properties": {
            "id_orden": {"type": "integer"},
            "placa": {"type": "string"},
            "marca": {"type": "string"},
            "modelo": {"type": "string"},
            "cliente": {"type": "string"},
            "mecanico": {"type": "string", "nullable": True},
            "estado": {"type": "string"},
            "descripcion_problema": {"type": "string"},
            "servicios": {
                "type": "array",
                "items": {"type": "object", "additionalProperties": True},
            },
            "repuestos": {
                "type": "array",
                "items": {"type": "object", "additionalProperties": True},
            },
            "costo_total": {"type": "number"},
        },
    }

    for recurso, datos in RECURSOS.items():
        nombre = recurso.capitalize()
        propiedades = {
            campo: {"type": datos["tipos"][campo]}
            for campo in datos["campos"]
        }
        esquemas[nombre] = {
            "type": "object",
            "properties": {
                datos["id"]: {"type": "integer"},
                **propiedades,
            },
        }
        esquemas[nombre + "Entrada"] = {
            "type": "object",
            "properties": propiedades,
            "required": datos["requeridos"],
        }

        rutas[f"/api/{recurso}"] = {
            "get": {
                "summary": f"Consultar {recurso}",
                "responses": {
                    "200": _respuesta_lista(nombre),
                    "404": _respuesta("El recurso no existe."),
                },
            },
            "post": {
                "summary": f"Registrar {recurso}",
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/json": {
                            "schema": {
                                "$ref": f"#/components/schemas/{nombre}Entrada"
                            }
                        }
                    },
                },
                "responses": {
                    "200": _respuesta_registro("Registro creado.", nombre),
                    "400": _respuesta(
                        "Faltan datos o hay valores inválidos.",
                        "#/components/schemas/Error",
                    ),
                    "409": _respuesta(
                        "El dato ya existe o tiene relaciones.",
                        "#/components/schemas/Error",
                    ),
                },
            },
        }
        rutas[f"/api/{recurso}/{{registro_id}}"] = {
            "parameters": [
                {
                    "name": "registro_id",
                    "in": "path",
                    "required": True,
                    "schema": {"type": "integer"},
                }
            ],
            "get": {
                "summary": f"Consultar un registro de {recurso}",
                "responses": {
                    "200": _respuesta_registro("Registro encontrado.", nombre),
                    "404": _respuesta(
                        "Registro no encontrado.", "#/components/schemas/Error"
                    ),
                },
            },
            "put": {
                "summary": f"Actualizar {recurso}",
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/json": {
                            "schema": {
                                "$ref": f"#/components/schemas/{nombre}Entrada"
                            }
                        }
                    },
                },
                "responses": {
                    "200": _respuesta_registro("Registro actualizado.", nombre),
                    "400": _respuesta("Hay valores inválidos.", "#/components/schemas/Error"),
                    "404": _respuesta("Registro no encontrado.", "#/components/schemas/Error"),
                    "409": _respuesta(
                        "El dato está relacionado o ya existe.",
                        "#/components/schemas/Error",
                    ),
                },
            },
            "delete": {
                "summary": f"Eliminar {recurso}",
                "responses": {
                    "200": {
                        "description": "Registro eliminado.",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {"mensaje": {"type": "string"}},
                                }
                            }
                        },
                    },
                    "404": _respuesta("Registro no encontrado.", "#/components/schemas/Error"),
                    "409": _respuesta(
                        "No se puede eliminar por sus relaciones.",
                        "#/components/schemas/Error",
                    ),
                },
            },
        }

    consultas = {
        "/api/consultas/motocicletas/{motocicleta_id}/historial": (
            "Historial de servicios de una motocicleta", ["motocicleta_id"]
        ),
        "/api/consultas/clientes/{cliente_id}/historial": (
            "Historial de mantenimiento de un cliente", ["cliente_id"]
        ),
        "/api/consultas/ordenes/pendientes": ("Órdenes pendientes de atención", []),
        "/api/consultas/servicios/periodo": (
            "Servicios realizados entre dos fechas", ["desde", "hasta"]
        ),
        "/api/consultas/ordenes/{orden_id}/repuestos": (
            "Repuestos usados en una orden", ["orden_id"]
        ),
        "/api/consultas/mecanicos/ordenes": (
            "Órdenes asignadas a los mecánicos", []
        ),
        "/api/consultas/ordenes/{orden_id}/costo": (
            "Costo total de una orden", ["orden_id"]
        ),
        "/api/consultas/motocicletas/pendientes": (
            "Motocicletas con órdenes pendientes", []
        ),
        "/api/consultas/ordenes/{orden_id}/detalle": (
            "Detalle de una orden con servicios y repuestos", ["orden_id"]
        ),
    }
    for ruta, (resumen, parametros) in consultas.items():
        entradas = []
        for nombre in parametros:
            es_fecha = nombre in ("desde", "hasta")
            entrada = {
                "name": nombre,
                "in": "query" if es_fecha else "path",
                "required": True,
                "schema": {"type": "string" if es_fecha else "integer"},
            }
            if es_fecha:
                entrada["description"] = "Usa el formato AAAA-MM-DD."
            entradas.append(entrada)
        if "costo" in ruta:
            datos_consulta = {"$ref": "#/components/schemas/CostoOrden"}
        elif "detalle" in ruta:
            datos_consulta = {"$ref": "#/components/schemas/DetalleOrden"}
        else:
            datos_consulta = {
                "type": "array",
                "items": {"type": "object", "additionalProperties": True},
            }
        respuesta_consulta = {
            "description": "Consulta completada.",
            "content": {
                "application/json": {
                    "schema": {
                        "type": "object",
                        "properties": {"datos": datos_consulta},
                        "required": ["datos"],
                    }
                }
            },
        }
        rutas[ruta] = {
            "get": {
                "summary": resumen,
                "parameters": entradas,
                "responses": {
                    "200": respuesta_consulta,
                    "400": _respuesta(
                        "Faltan parámetros o tienen formato inválido.",
                        "#/components/schemas/Error",
                    ),
                    "404": _respuesta(
                        "No se encontró el registro solicitado.",
                        "#/components/schemas/Error",
                    ),
                },
            }
        }

    return {
        "openapi": "3.0.3",
        "info": {
            "title": "API del Taller de Motocicletas",
            "version": "1.0.0",
            "description": (
                "API REST del proyecto de mantenimiento de motocicletas. "
                "Los datos se administran con Flask y MySQL."
            ),
        },
        "servers": [{"url": "/", "description": "Servidor actual"}],
        "paths": rutas,
        "components": {"schemas": esquemas},
    }
