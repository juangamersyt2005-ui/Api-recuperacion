from datetime import datetime
from decimal import Decimal, InvalidOperation

from app.errores import ErrorApi
from Models import RECURSOS
from app.repositorios import recursos as repositorio


ESTADOS_ORDEN = ("pendiente", "en_proceso", "cerrada")


def _validar_numero(nombre, valor, minimo=0):
    try:
        if isinstance(valor, bool):
            raise InvalidOperation
        numero = Decimal(str(valor))
    except (InvalidOperation, TypeError):
        raise ErrorApi(f"El campo {nombre} debe ser un número.")
    if numero < minimo:
        raise ErrorApi(f"El campo {nombre} no puede ser menor que {minimo}.")


def _validar_entero(nombre, valor, minimo=0):
    _validar_numero(nombre, valor, minimo)
    numero = Decimal(str(valor))
    if numero != numero.to_integral_value():
        raise ErrorApi(f"El campo {nombre} debe ser un número entero.")


def _limpiar(recurso, datos):
    if not isinstance(datos, dict):
        raise ErrorApi("El cuerpo debe ser un objeto JSON.")
    campos = RECURSOS[recurso]["campos"]
    desconocidos = [campo for campo in datos if campo not in campos]
    if desconocidos:
        raise ErrorApi("Estos campos no están permitidos: " + ", ".join(desconocidos))
    for campo in RECURSOS[recurso]["requeridos"]:
        if campo in datos and (
            datos[campo] is None
            or (isinstance(datos[campo], str) and not datos[campo].strip())
        ):
            raise ErrorApi(f"El campo {campo} es obligatorio.")
    for campo, valor in datos.items():
        if valor is None:
            continue
        tipo = RECURSOS[recurso]["tipos"][campo]
        if tipo == "string" and not isinstance(valor, str):
            raise ErrorApi(f"El campo {campo} debe ser texto.")
        if tipo == "integer":
            _validar_entero(campo, valor)
        if tipo == "number":
            _validar_numero(campo, valor)
        if tipo == "boolean" and not isinstance(valor, bool):
            raise ErrorApi(f"El campo {campo} debe ser verdadero o falso.")
    return dict(datos)


def _verificar_mecanico_activo(mecanico_id):
    if mecanico_id is None:
        return
    mecanico = repositorio.buscar("mecanicos", mecanico_id)
    if not mecanico:
        raise ErrorApi("El mecánico indicado no existe.", 404)
    if not mecanico["activo"]:
        raise ErrorApi("Solo se puede asignar un mecánico activo.")


def _verificar_orden_abierta(orden_id):
    orden = repositorio.buscar("ordenes", orden_id)
    if not orden:
        raise ErrorApi("La orden de trabajo indicada no existe.", 404)
    if orden["estado"] == "cerrada":
        raise ErrorApi("No se pueden cambiar detalles de una orden cerrada.")
    return orden


def _comprobar_campos_obligatorios(recurso, datos):
    faltantes = [
        campo for campo in RECURSOS[recurso]["requeridos"] if campo not in datos
    ]
    if faltantes:
        raise ErrorApi("Faltan datos obligatorios: " + ", ".join(faltantes))


def listar(recurso):
    if recurso not in RECURSOS:
        raise ErrorApi("El recurso no existe.", 404)
    return repositorio.listar(recurso)


def obtener(recurso, registro_id):
    if recurso not in RECURSOS:
        raise ErrorApi("El recurso no existe.", 404)
    registro = repositorio.buscar(recurso, registro_id)
    if not registro:
        raise ErrorApi("No se encontró el registro.", 404)
    return registro


def crear(recurso, datos_entrada):
    if recurso not in RECURSOS:
        raise ErrorApi("El recurso no existe.", 404)
    datos = _limpiar(recurso, datos_entrada)
    _comprobar_campos_obligatorios(recurso, datos)

    if recurso == "ordenes":
        _verificar_mecanico_activo(datos.get("id_mecanico"))
        estado = datos.get("estado", "pendiente")
        if estado not in ESTADOS_ORDEN:
            raise ErrorApi("El estado debe ser pendiente, en_proceso o cerrada.")
        if estado == "cerrada":
            raise ErrorApi(
                "Crea la orden abierta y agrega sus servicios antes de cerrarla."
            )

    if recurso == "servicios":
        _validar_numero("precio", datos["precio"])
    if recurso == "repuestos":
        _validar_numero("precio_unitario", datos["precio_unitario"])
        _validar_numero("stock", datos["stock"])
    if recurso in ("detalle_servicios", "detalle_repuestos"):
        datos.setdefault("cantidad", 1)
        _validar_entero("cantidad", datos["cantidad"], minimo=1)
        _verificar_orden_abierta(datos["id_orden"])
        if recurso == "detalle_servicios":
            servicio = repositorio.buscar("servicios", datos["id_servicio"])
            if not servicio:
                raise ErrorApi("El servicio indicado no existe.", 404)
            if not servicio["activo"]:
                raise ErrorApi("No se pueden agregar servicios inactivos.")
            datos.setdefault("precio_aplicado", servicio["precio"])
        else:
            repuesto = repositorio.buscar("repuestos", datos["id_repuesto"])
            if not repuesto:
                raise ErrorApi("El repuesto indicado no existe.", 404)
            datos.setdefault("precio_aplicado", repuesto["precio_unitario"])
        _validar_numero("precio_aplicado", datos["precio_aplicado"])

    return repositorio.crear(recurso, datos)


def actualizar(recurso, registro_id, datos_entrada):
    if recurso not in RECURSOS:
        raise ErrorApi("El recurso no existe.", 404)
    anterior = obtener(recurso, registro_id)
    datos = _limpiar(recurso, datos_entrada)
    if not datos:
        raise ErrorApi("Escribe al menos un dato para actualizar.")

    if recurso == "ordenes":
        if anterior["estado"] == "cerrada":
            raise ErrorApi("Una orden cerrada no se puede modificar.")
        _verificar_mecanico_activo(
            datos.get("id_mecanico", anterior["id_mecanico"])
        )
        estado_nuevo = datos.get("estado", anterior["estado"])
        if estado_nuevo not in ESTADOS_ORDEN:
            raise ErrorApi("El estado debe ser pendiente, en_proceso o cerrada.")
        if estado_nuevo == "pendiente" and anterior["estado"] != "pendiente":
            raise ErrorApi(
                "Una orden que empezó su atención no puede volver a pendiente."
            )
        if estado_nuevo == "cerrada":
            if datos.get("id_mecanico", anterior["id_mecanico"]) is None:
                raise ErrorApi("Asigna un mecánico antes de cerrar la orden.")
            if repositorio.contar_servicios_de_orden(registro_id) == 0:
                raise ErrorApi("Agrega al menos un servicio antes de cerrar la orden.")
            datos["fecha_cierre"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if recurso == "servicios" and "precio" in datos:
        _validar_numero("precio", datos["precio"])
    if recurso == "repuestos":
        if "precio_unitario" in datos:
            _validar_numero("precio_unitario", datos["precio_unitario"])
        if "stock" in datos:
            _validar_numero("stock", datos["stock"])
    if recurso in ("detalle_servicios", "detalle_repuestos"):
        _verificar_orden_abierta(anterior["id_orden"])
        orden_id = datos.get("id_orden", anterior["id_orden"])
        _verificar_orden_abierta(orden_id)
        if "cantidad" in datos:
            _validar_entero("cantidad", datos["cantidad"], minimo=1)
        clave = "id_servicio" if recurso == "detalle_servicios" else "id_repuesto"
        if clave in datos:
            recurso_elemento = (
                "servicios" if recurso == "detalle_servicios" else "repuestos"
            )
            elemento = repositorio.buscar(recurso_elemento, datos[clave])
            if not elemento:
                raise ErrorApi("El elemento indicado no existe.", 404)
            if recurso == "detalle_servicios":
                if not elemento["activo"]:
                    raise ErrorApi("No se pueden agregar servicios inactivos.")
                datos.setdefault("precio_aplicado", elemento["precio"])
            else:
                datos.setdefault("precio_aplicado", elemento["precio_unitario"])
        if "precio_aplicado" in datos:
            _validar_numero("precio_aplicado", datos["precio_aplicado"])

    actualizado = repositorio.actualizar(recurso, registro_id, datos)
    if not actualizado:
        raise ErrorApi("No se encontró el registro.", 404)
    return actualizado


def eliminar(recurso, registro_id):
    if recurso not in RECURSOS:
        raise ErrorApi("El recurso no existe.", 404)
    anterior = obtener(recurso, registro_id)
    if recurso == "ordenes" and anterior["estado"] == "cerrada":
        raise ErrorApi("Una orden cerrada no se puede eliminar.")
    if not repositorio.eliminar(recurso, registro_id):
        raise ErrorApi("No se encontró el registro.", 404)
    return {"mensaje": "Registro eliminado correctamente."}
