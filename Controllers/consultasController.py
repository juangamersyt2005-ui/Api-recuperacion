from flask import jsonify

from Services import consultasService as servicio


class consultasController:
    @staticmethod
    def historial_motocicleta(motocicleta_id):
        return jsonify(datos=servicio.historial_motocicleta(motocicleta_id)), 200

    @staticmethod
    def historial_cliente(cliente_id):
        return jsonify(datos=servicio.historial_cliente(cliente_id)), 200

    @staticmethod
    def ordenes_pendientes():
        return jsonify(datos=servicio.ordenes_pendientes()), 200

    @staticmethod
    def servicios_por_periodo(desde, hasta):
        return jsonify(datos=servicio.servicios_por_periodo(desde, hasta)), 200

    @staticmethod
    def repuestos_de_orden(orden_id):
        return jsonify(datos=servicio.repuestos_de_orden(orden_id)), 200

    @staticmethod
    def ordenes_de_mecanicos():
        return jsonify(datos=servicio.ordenes_de_mecanicos()), 200

    @staticmethod
    def costo_orden(orden_id):
        return jsonify(datos=servicio.costo_orden(orden_id)), 200

    @staticmethod
    def motocicletas_pendientes():
        return jsonify(datos=servicio.motocicletas_pendientes()), 200

    @staticmethod
    def detalle_orden(orden_id):
        return jsonify(datos=servicio.detalle_orden(orden_id)), 200
