-- Datos del SQL entregado. Ejecutar una vez en una base vacia.

INSERT IGNORE INTO clientes
(id_cliente, nombre, documento, telefono, correo, direccion)
VALUES
(1, 'Laura Gómez', 'CC-1001001', '3001112233',
 'laura@example.com', 'Calle 10'),
(2, 'Carlos Ruiz', 'CC-1001002', '3002223344',
 'carlos@example.com', 'Carrera 20'),
(3, 'Ana Torres', 'CC-1001003', '3003334455',
 'ana@example.com', 'Calle 30');

INSERT IGNORE INTO mecanicos
(id_mecanico, nombre, documento, telefono, especialidad, activo)
VALUES
(1, 'Andrés Pérez', 'CC-2002001', '3101112233', 'Motor', TRUE),
(2, 'Diana Rojas', 'CC-2002002', '3102223344', 'Frenos', TRUE);

INSERT IGNORE INTO motocicletas
(id_motocicleta, id_cliente, placa, marca, modelo, anio, cilindraje, kilometraje)
VALUES
(1, 1, 'ABC12A', 'Yamaha', 'FZ 2.0', 2022, 150, 12500),
(2, 2, 'BCD34B', 'Honda', 'CB 160', 2021, 160, 18400),
(3, 3, 'CDE56C', 'AKT', 'NKD 125', 2023, 125, 6300);

INSERT IGNORE INTO servicios
(id_servicio, nombre, descripcion, precio, activo)
VALUES
(1, 'Cambio de aceite', 'Cambio de aceite del motor', 45000, TRUE),
(2, 'Revisión de frenos', 'Inspección y ajuste de frenos', 30000, TRUE),
(3, 'Ajuste de cadena', 'Limpieza y tensión de cadena', 18000, TRUE);

INSERT IGNORE INTO repuestos
(id_repuesto, codigo, nombre, descripcion, stock, precio_unitario)
VALUES
(1, 'ACE-001', 'Filtro de aceite', 'Filtro compatible con varias motos', 9, 18000),
(2, 'FRE-001', 'Pastillas de freno', 'Juego delantero', 6, 42000),
(3, 'CAD-001', 'Kit de arrastre', 'Cadena, piñón y catalina', 4, 95000),
(4, 'ACE-002', 'Aceite 4T', 'Botella de un litro', 15, 26000);

INSERT IGNORE INTO ordenes_trabajo
(id_orden, id_motocicleta, id_mecanico, fecha_ingreso,
 descripcion_problema, estado)
VALUES
(1, 1, 1, CURRENT_TIMESTAMP,
 'Mantenimiento preventivo', 'en_proceso'),

(2, 2, NULL, CURRENT_TIMESTAMP,
 'Revisar ruido en la rueda trasera', 'pendiente'),

(3, 3, 2, DATE_SUB(CURRENT_TIMESTAMP, INTERVAL 15 DAY),
 'Ajuste general de frenos', 'cerrada');

INSERT IGNORE INTO detalle_servicios
(id_detalle_servicio, id_orden, id_servicio, cantidad, precio_aplicado)
VALUES
(1, 1, 1, 1, 45000),
(2, 3, 2, 1, 30000);

INSERT IGNORE INTO detalle_repuestos
(id_detalle_repuesto, id_orden, id_repuesto, cantidad, precio_aplicado)
VALUES
(1, 1, 1, 1, 18000);
