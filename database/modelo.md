# Modelo de la base de datos

La base usa ocho tablas relacionadas, seg?n el esquema SQL entregado.

## Tablas y campos

- **clientes:** `id_cliente`, `nombre`, `documento`, `telefono`, `correo`, `direccion`, `fecha_registro`.
- **mecanicos:** `id_mecanico`, `nombre`, `documento`, `telefono`, `especialidad`, `activo`.
- **motocicletas:** `id_motocicleta`, `id_cliente`, `placa`, `marca`, `modelo`, `anio`, `cilindraje`, `kilometraje`.
- **servicios:** `id_servicio`, `nombre`, `descripcion`, `precio`, `activo`.
- **repuestos:** `id_repuesto`, `codigo`, `nombre`, `descripcion`, `stock`, `precio_unitario`.
- **ordenes_trabajo:** `id_orden`, `id_motocicleta`, `id_mecanico`, `fecha_ingreso`, `fecha_cierre`, `descripcion_problema`, `estado`, `observaciones`.
- **detalle_servicios:** `id_detalle_servicio`, `id_orden`, `id_servicio`, `cantidad`, `precio_aplicado`.
- **detalle_repuestos:** `id_detalle_repuesto`, `id_orden`, `id_repuesto`, `cantidad`, `precio_aplicado`.

## Relaciones

- Un cliente puede tener varias motocicletas. Cada motocicleta pertenece a un cliente.
- Una motocicleta puede tener varias ?rdenes de trabajo.
- Un mec?nico puede estar asignado a varias ?rdenes. La asignaci?n puede quedar vac?a.
- Cada orden puede tener varios detalles de servicios y de repuestos.
- Cada detalle de servicio apunta a un servicio del cat?logo.
- Cada detalle de repuesto apunta a un repuesto del inventario.

Las llaves for?neas impiden borrar registros que todav?a est?n relacionados.
