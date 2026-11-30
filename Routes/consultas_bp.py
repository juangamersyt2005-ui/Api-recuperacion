from flask import Blueprint, request

from Controllers.consultasController import consultasController


consultas_bp = Blueprint("consultas_bp", __name__)


@consultas_bp.get("/motocicletas/<int:motocicleta_id>/historial")
def historial_motocicleta(motocicleta_id):
    return consultasController.historial_motocicleta(motocicleta_id)


@consultas_bp.get("/clientes/<int:cliente_id>/historial")
def historial_cliente(cliente_id):
    return consultasController.historial_cliente(cliente_id)


@consultas_bp.get("/ordenes/pendientes")
def ordenes_pendientes():
    return consultasController.ordenes_pendientes()


@consultas_bp.get("/servicios/periodo")
def servicios_por_periodo():
    return consultasController.servicios_por_periodo(
        request.args.get("desde"), request.args.get("hasta")
    )


@consultas_bp.get("/ordenes/<int:orden_id>/repuestos")
def repuestos_de_orden(orden_id):
    return consultasController.repuestos_de_orden(orden_id)


@consultas_bp.get("/mecanicos/ordenes")
def ordenes_de_mecanicos():
    return consultasController.ordenes_de_mecanicos()


@consultas_bp.get("/ordenes/<int:orden_id>/costo")
def costo_orden(orden_id):
    return consultasController.costo_orden(orden_id)


@consultas_bp.get("/motocicletas/pendientes")
def motocicletas_pendientes():
    return consultasController.motocicletas_pendientes()


@consultas_bp.get("/ordenes/<int:orden_id>/detalle")
def detalle_orden(orden_id):
    return consultasController.detalle_orden(orden_id)
