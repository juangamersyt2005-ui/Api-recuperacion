from datetime import date

from app.errores import ErrorApi
from app.repositorios import consultas as repositorio
from app.repositorios import recursos as repositorio_recursos


def historial_motocicleta(motocicleta_id):
    if not repositorio_recursos.buscar("motocicletas", motocicleta_id):
        raise ErrorApi("No se encontró la motocicleta.", 404)
    return repositorio.historial_motocicleta(motocicleta_id)


def historial_cliente(cliente_id):
    if not repositorio_recursos.buscar("clientes", cliente_id):
        raise ErrorApi("No se encontró el cliente.", 404)
    return repositorio.historial_cliente(cliente_id)


def servicios_por_periodo(desde, hasta):
    try:
        fecha_desde = date.fromisoformat(desde)
        fecha_hasta = date.fromisoformat(hasta)
    except (TypeError, ValueError):
        raise ErrorApi("Usa fechas con el formato AAAA-MM-DD.")
    if fecha_desde > fecha_hasta:
        raise ErrorApi("La fecha desde no puede ser posterior a la fecha hasta.")
    return repositorio.servicios_por_periodo(fecha_desde, fecha_hasta)


def costo_orden(orden_id):
    resultado = repositorio.costo_orden(orden_id)
    if not resultado:
        raise ErrorApi("No se encontró la orden.", 404)
    return resultado


def detalle_orden(orden_id):
    resultado = repositorio.detalle_completo_orden(orden_id)
    if not resultado:
        raise ErrorApi("No se encontró la orden.", 404)
    return resultado


def ordenes_pendientes():
    return repositorio.ordenes_pendientes()


def repuestos_de_orden(orden_id):
    return repositorio.repuestos_de_orden(orden_id)


def ordenes_de_mecanicos():
    return repositorio.ordenes_de_mecanicos()


def motocicletas_pendientes():
    return repositorio.motocicletas_con_servicios_pendientes()
