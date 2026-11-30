from app.conexion import obtener_conexion


def consultar(consulta, parametros=()):
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(consulta, parametros)
            return cursor.fetchall()


def buscar_uno(consulta, parametros=()):
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(consulta, parametros)
            return cursor.fetchone()


def historial_motocicleta(motocicleta_id):
    return consultar(
        """
        SELECT o.id_orden, o.fecha_ingreso, o.fecha_cierre, o.estado,
               o.descripcion_problema, m.placa, c.nombre AS cliente,
               COALESCE(s.total_servicios, 0) + COALESCE(r.total_repuestos, 0)
                   AS costo_total
        FROM ordenes_trabajo o
        JOIN motocicletas m ON m.id_motocicleta = o.id_motocicleta
        JOIN clientes c ON c.id_cliente = m.id_cliente
        LEFT JOIN (
            SELECT id_orden, SUM(cantidad * precio_aplicado) AS total_servicios
            FROM detalle_servicios GROUP BY id_orden
        ) s ON s.id_orden = o.id_orden
        LEFT JOIN (
            SELECT id_orden, SUM(cantidad * precio_aplicado) AS total_repuestos
            FROM detalle_repuestos GROUP BY id_orden
        ) r ON r.id_orden = o.id_orden
        WHERE o.id_motocicleta = %s
        ORDER BY o.fecha_ingreso DESC
        """,
        (motocicleta_id,),
    )


def historial_cliente(cliente_id):
    return consultar(
        """
        SELECT c.id_cliente, c.nombre AS cliente, m.id_motocicleta, m.placa,
               m.marca, m.modelo, o.id_orden, o.fecha_ingreso, o.estado,
               COALESCE(s.total_servicios, 0) + COALESCE(r.total_repuestos, 0)
                   AS costo_total
        FROM clientes c
        JOIN motocicletas m ON m.id_cliente = c.id_cliente
        LEFT JOIN ordenes_trabajo o ON o.id_motocicleta = m.id_motocicleta
        LEFT JOIN (
            SELECT id_orden, SUM(cantidad * precio_aplicado) AS total_servicios
            FROM detalle_servicios GROUP BY id_orden
        ) s ON s.id_orden = o.id_orden
        LEFT JOIN (
            SELECT id_orden, SUM(cantidad * precio_aplicado) AS total_repuestos
            FROM detalle_repuestos GROUP BY id_orden
        ) r ON r.id_orden = o.id_orden
        WHERE c.id_cliente = %s
        ORDER BY o.fecha_ingreso DESC
        """,
        (cliente_id,),
    )


def ordenes_pendientes():
    return consultar(
        """
        SELECT o.id_orden, o.fecha_ingreso, o.estado, o.descripcion_problema,
               m.placa, c.nombre AS cliente
        FROM ordenes_trabajo o
        JOIN motocicletas m ON m.id_motocicleta = o.id_motocicleta
        JOIN clientes c ON c.id_cliente = m.id_cliente
        WHERE o.estado <> 'cerrada'
        ORDER BY o.fecha_ingreso
        """
    )


def servicios_por_periodo(desde, hasta):
    return consultar(
        """
        SELECT s.id_servicio, s.nombre AS servicio,
               COUNT(ds.id_detalle_servicio) AS veces_realizado,
               SUM(ds.cantidad * ds.precio_aplicado) AS total_recaudado
        FROM detalle_servicios ds
        JOIN servicios s ON s.id_servicio = ds.id_servicio
        JOIN ordenes_trabajo o ON o.id_orden = ds.id_orden
        WHERE o.estado = 'cerrada'
          AND DATE(o.fecha_cierre) BETWEEN %s AND %s
        GROUP BY s.id_servicio, s.nombre
        ORDER BY veces_realizado DESC
        """,
        (desde, hasta),
    )


def repuestos_de_orden(orden_id):
    return consultar(
        """
        SELECT r.id_repuesto, r.codigo, r.nombre, dr.cantidad,
               dr.precio_aplicado,
               dr.cantidad * dr.precio_aplicado AS subtotal
        FROM detalle_repuestos dr
        JOIN repuestos r ON r.id_repuesto = dr.id_repuesto
        WHERE dr.id_orden = %s
        ORDER BY r.nombre
        """,
        (orden_id,),
    )


def ordenes_de_mecanicos():
    return consultar(
        """
        SELECT me.id_mecanico, me.nombre AS mecanico, o.id_orden,
               o.fecha_ingreso, o.estado, mo.placa, o.descripcion_problema
        FROM mecanicos me
        JOIN ordenes_trabajo o ON o.id_mecanico = me.id_mecanico
        JOIN motocicletas mo ON mo.id_motocicleta = o.id_motocicleta
        ORDER BY me.nombre, o.fecha_ingreso DESC
        """
    )


def costo_orden(orden_id):
    return buscar_uno(
        """
        SELECT o.id_orden,
               COALESCE(s.total_servicios, 0) AS total_servicios,
               COALESCE(r.total_repuestos, 0) AS total_repuestos,
               COALESCE(s.total_servicios, 0) + COALESCE(r.total_repuestos, 0)
                   AS costo_total
        FROM ordenes_trabajo o
        LEFT JOIN (
            SELECT id_orden, SUM(cantidad * precio_aplicado) AS total_servicios
            FROM detalle_servicios GROUP BY id_orden
        ) s ON s.id_orden = o.id_orden
        LEFT JOIN (
            SELECT id_orden, SUM(cantidad * precio_aplicado) AS total_repuestos
            FROM detalle_repuestos GROUP BY id_orden
        ) r ON r.id_orden = o.id_orden
        WHERE o.id_orden = %s
        """,
        (orden_id,),
    )


def motocicletas_con_servicios_pendientes():
    return consultar(
        """
        SELECT DISTINCT m.id_motocicleta, m.placa, m.marca, m.modelo,
               c.id_cliente, c.nombre AS cliente
        FROM motocicletas m
        JOIN clientes c ON c.id_cliente = m.id_cliente
        JOIN ordenes_trabajo o ON o.id_motocicleta = m.id_motocicleta
        WHERE o.estado <> 'cerrada'
        ORDER BY m.placa
        """
    )


def detalle_completo_orden(orden_id):
    orden = buscar_uno(
        """
        SELECT o.*, m.placa, m.marca, m.modelo, c.nombre AS cliente,
               c.telefono AS telefono_cliente, me.nombre AS mecanico
        FROM ordenes_trabajo o
        JOIN motocicletas m ON m.id_motocicleta = o.id_motocicleta
        JOIN clientes c ON c.id_cliente = m.id_cliente
        LEFT JOIN mecanicos me ON me.id_mecanico = o.id_mecanico
        WHERE o.id_orden = %s
        """,
        (orden_id,),
    )
    if not orden:
        return None
    orden["servicios"] = consultar(
        """
        SELECT ds.id_detalle_servicio, s.nombre, ds.cantidad, ds.precio_aplicado,
               ds.cantidad * ds.precio_aplicado AS subtotal
        FROM detalle_servicios ds
        JOIN servicios s ON s.id_servicio = ds.id_servicio
        WHERE ds.id_orden = %s
        """,
        (orden_id,),
    )
    orden["repuestos"] = repuestos_de_orden(orden_id)
    costo = costo_orden(orden_id)
    orden["costo_total"] = costo["costo_total"]
    return orden
