from app.conexion import obtener_conexion
from app.errores import ErrorApi
from app.recursos import RECURSOS


def _configuracion(recurso):
    return RECURSOS[recurso]


def listar(recurso):
    datos = _configuracion(recurso)
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(
                f"SELECT * FROM {datos['tabla']} ORDER BY {datos['id']} DESC"
            )
            return cursor.fetchall()


def buscar(recurso, registro_id):
    datos = _configuracion(recurso)
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(
                f"SELECT * FROM {datos['tabla']} WHERE {datos['id']} = %s",
                (registro_id,),
            )
            return cursor.fetchone()


def _comprobar_orden_abierta(cursor, orden_id):
    cursor.execute(
        "SELECT estado FROM ordenes_trabajo WHERE id_orden = %s FOR UPDATE",
        (orden_id,),
    )
    orden = cursor.fetchone()
    if not orden:
        raise ErrorApi("La orden de trabajo indicada no existe.", 404)
    if orden["estado"] == "cerrada":
        raise ErrorApi("No se pueden cambiar detalles de una orden cerrada.")


def crear(recurso, datos):
    configuracion = _configuracion(recurso)
    columnas = list(datos.keys())
    nombres = ", ".join(columnas)
    valores = ", ".join(["%s"] * len(columnas))
    consulta = f"INSERT INTO {configuracion['tabla']} ({nombres}) VALUES ({valores})"

    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            if recurso == "detalle_repuestos":
                _comprobar_orden_abierta(cursor, datos["id_orden"])
                cursor.execute(
                    "SELECT stock FROM repuestos WHERE id_repuesto = %s FOR UPDATE",
                    (datos["id_repuesto"],),
                )
                repuesto = cursor.fetchone()
                if not repuesto:
                    raise ErrorApi("El repuesto indicado no existe.", 404)
                if repuesto["stock"] < datos["cantidad"]:
                    raise ErrorApi("No hay suficientes unidades en el inventario.")
                cursor.execute(consulta, tuple(datos.values()))
                nuevo_id = cursor.lastrowid
                cursor.execute(
                    "UPDATE repuestos SET stock = stock - %s WHERE id_repuesto = %s",
                    (datos["cantidad"], datos["id_repuesto"]),
                )
            elif recurso == "detalle_servicios":
                _comprobar_orden_abierta(cursor, datos["id_orden"])
                cursor.execute(consulta, tuple(datos.values()))
                nuevo_id = cursor.lastrowid
            else:
                cursor.execute(consulta, tuple(datos.values()))
                nuevo_id = cursor.lastrowid
        conexion.commit()
    return buscar(recurso, nuevo_id)


def actualizar(recurso, registro_id, datos):
    configuracion = _configuracion(recurso)
    columnas = list(datos.keys())
    asignaciones = ", ".join(f"{campo} = %s" for campo in columnas)
    consulta = (
        f"UPDATE {configuracion['tabla']} SET {asignaciones} "
        f"WHERE {configuracion['id']} = %s"
    )

    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            if recurso == "detalle_repuestos":
                cursor.execute(
                    "SELECT * FROM detalle_repuestos "
                    "WHERE id_detalle_repuesto = %s FOR UPDATE",
                    (registro_id,),
                )
                detalle = cursor.fetchone()
                if not detalle:
                    return None
                orden_id = datos.get("id_orden", detalle["id_orden"])
                repuesto_id = datos.get("id_repuesto", detalle["id_repuesto"])
                cantidad = datos.get("cantidad", detalle["cantidad"])
                _comprobar_orden_abierta(cursor, detalle["id_orden"])
                if orden_id != detalle["id_orden"]:
                    _comprobar_orden_abierta(cursor, orden_id)
                cursor.execute(
                    "UPDATE repuestos SET stock = stock + %s WHERE id_repuesto = %s",
                    (detalle["cantidad"], detalle["id_repuesto"]),
                )
                cursor.execute(
                    "SELECT stock FROM repuestos WHERE id_repuesto = %s FOR UPDATE",
                    (repuesto_id,),
                )
                repuesto = cursor.fetchone()
                if not repuesto:
                    raise ErrorApi("El repuesto indicado no existe.", 404)
                if repuesto["stock"] < cantidad:
                    raise ErrorApi("No hay suficientes unidades en el inventario.")
                cursor.execute(
                    "UPDATE repuestos SET stock = stock - %s WHERE id_repuesto = %s",
                    (cantidad, repuesto_id),
                )
            elif recurso == "detalle_servicios":
                cursor.execute(
                    "SELECT id_orden FROM detalle_servicios "
                    "WHERE id_detalle_servicio = %s",
                    (registro_id,),
                )
                detalle = cursor.fetchone()
                if not detalle:
                    return None
                _comprobar_orden_abierta(
                    cursor, datos.get("id_orden", detalle["id_orden"])
                )
            cursor.execute(consulta, tuple(datos.values()) + (registro_id,))
        conexion.commit()
    return buscar(recurso, registro_id)


def eliminar(recurso, registro_id):
    configuracion = _configuracion(recurso)
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            if recurso == "detalle_repuestos":
                cursor.execute(
                    "SELECT id_orden, id_repuesto, cantidad FROM detalle_repuestos "
                    "WHERE id_detalle_repuesto = %s FOR UPDATE",
                    (registro_id,),
                )
                detalle = cursor.fetchone()
                if not detalle:
                    return False
                _comprobar_orden_abierta(cursor, detalle["id_orden"])
                cursor.execute(
                    "UPDATE repuestos SET stock = stock + %s WHERE id_repuesto = %s",
                    (detalle["cantidad"], detalle["id_repuesto"]),
                )
            elif recurso == "detalle_servicios":
                cursor.execute(
                    "SELECT id_orden FROM detalle_servicios "
                    "WHERE id_detalle_servicio = %s FOR UPDATE",
                    (registro_id,),
                )
                detalle = cursor.fetchone()
                if not detalle:
                    return False
                _comprobar_orden_abierta(cursor, detalle["id_orden"])
            elif recurso == "ordenes":
                cursor.execute(
                    "SELECT estado FROM ordenes_trabajo "
                    "WHERE id_orden = %s FOR UPDATE",
                    (registro_id,),
                )
                orden = cursor.fetchone()
                if not orden:
                    return False
                if orden["estado"] == "cerrada":
                    raise ErrorApi("Una orden cerrada no se puede eliminar.")
                cursor.execute(
                    "SELECT id_repuesto, SUM(cantidad) AS cantidad "
                    "FROM detalle_repuestos WHERE id_orden = %s GROUP BY id_repuesto",
                    (registro_id,),
                )
                for repuesto in cursor.fetchall():
                    cursor.execute(
                        "UPDATE repuestos SET stock = stock + %s "
                        "WHERE id_repuesto = %s",
                        (repuesto["cantidad"], repuesto["id_repuesto"]),
                    )
                cursor.execute(
                    "DELETE FROM detalle_repuestos WHERE id_orden = %s",
                    (registro_id,),
                )
                cursor.execute(
                    "DELETE FROM detalle_servicios WHERE id_orden = %s",
                    (registro_id,),
                )
            cursor.execute(
                f"DELETE FROM {configuracion['tabla']} "
                f"WHERE {configuracion['id']} = %s",
                (registro_id,),
            )
            eliminado = cursor.rowcount > 0
        conexion.commit()
    return eliminado


def contar_servicios_de_orden(orden_id):
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(
                "SELECT COUNT(*) AS total FROM detalle_servicios WHERE id_orden = %s",
                (orden_id,),
            )
            return cursor.fetchone()["total"]
