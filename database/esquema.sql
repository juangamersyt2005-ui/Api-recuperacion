-- Tablas del taller. Ejecutar dentro de la base seleccionada en .env.

CREATE TABLE IF NOT EXISTS clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    documento VARCHAR(30) NOT NULL UNIQUE,
    telefono VARCHAR(30),
    correo VARCHAR(120),
    direccion VARCHAR(180),
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS mecanicos (
    id_mecanico INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    documento VARCHAR(30) NOT NULL UNIQUE,
    telefono VARCHAR(30),
    especialidad VARCHAR(120),
    activo BOOLEAN NOT NULL DEFAULT TRUE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS motocicletas (
    id_motocicleta INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT NOT NULL,
    placa VARCHAR(15) NOT NULL UNIQUE,
    marca VARCHAR(60) NOT NULL,
    modelo VARCHAR(60) NOT NULL,
    anio SMALLINT,
    cilindraje SMALLINT,
    kilometraje INT NOT NULL DEFAULT 0,

    CONSTRAINT fk_motocicleta_cliente
        FOREIGN KEY (id_cliente)
        REFERENCES clientes(id_cliente)
        ON UPDATE CASCADE ON DELETE RESTRICT,

    CONSTRAINT chk_motocicleta_kilometraje
        CHECK (kilometraje >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS servicios (
    id_servicio INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    descripcion VARCHAR(240),
    precio DECIMAL(10,2) NOT NULL,
    activo BOOLEAN NOT NULL DEFAULT TRUE,

    CONSTRAINT chk_servicio_precio
        CHECK (precio >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS repuestos (
    id_repuesto INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(40) NOT NULL UNIQUE,
    nombre VARCHAR(120) NOT NULL,
    descripcion VARCHAR(240),
    stock INT NOT NULL DEFAULT 0,
    precio_unitario DECIMAL(10,2) NOT NULL,

    CONSTRAINT chk_repuesto_stock
        CHECK (stock >= 0),

    CONSTRAINT chk_repuesto_precio
        CHECK (precio_unitario >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS ordenes_trabajo (
    id_orden INT AUTO_INCREMENT PRIMARY KEY,
    id_motocicleta INT NOT NULL,
    id_mecanico INT,
    fecha_ingreso DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    fecha_cierre DATETIME,
    descripcion_problema VARCHAR(500) NOT NULL,

    estado ENUM(
        'pendiente',
        'en_proceso',
        'cerrada'
    ) NOT NULL DEFAULT 'pendiente',

    observaciones VARCHAR(500),

    CONSTRAINT fk_orden_motocicleta
        FOREIGN KEY (id_motocicleta)
        REFERENCES motocicletas(id_motocicleta)
        ON UPDATE CASCADE ON DELETE RESTRICT,

    CONSTRAINT fk_orden_mecanico
        FOREIGN KEY (id_mecanico)
        REFERENCES mecanicos(id_mecanico)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS detalle_servicios (
    id_detalle_servicio INT AUTO_INCREMENT PRIMARY KEY,
    id_orden INT NOT NULL,
    id_servicio INT NOT NULL,
    cantidad INT NOT NULL DEFAULT 1,
    precio_aplicado DECIMAL(10,2) NOT NULL,

    CONSTRAINT fk_detalle_servicio_orden
        FOREIGN KEY (id_orden)
        REFERENCES ordenes_trabajo(id_orden)
        ON UPDATE CASCADE ON DELETE RESTRICT,

    CONSTRAINT fk_detalle_servicio_catalogo
        FOREIGN KEY (id_servicio)
        REFERENCES servicios(id_servicio)
        ON UPDATE CASCADE ON DELETE RESTRICT,

    CONSTRAINT chk_detalle_servicio_cantidad
        CHECK (cantidad > 0),

    CONSTRAINT chk_detalle_servicio_precio
        CHECK (precio_aplicado >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS detalle_repuestos (
    id_detalle_repuesto INT AUTO_INCREMENT PRIMARY KEY,
    id_orden INT NOT NULL,
    id_repuesto INT NOT NULL,
    cantidad INT NOT NULL,
    precio_aplicado DECIMAL(10,2) NOT NULL,

    CONSTRAINT fk_detalle_repuesto_orden
        FOREIGN KEY (id_orden)
        REFERENCES ordenes_trabajo(id_orden)
        ON UPDATE CASCADE ON DELETE RESTRICT,

    CONSTRAINT fk_detalle_repuesto_catalogo
        FOREIGN KEY (id_repuesto)
        REFERENCES repuestos(id_repuesto)
        ON UPDATE CASCADE ON DELETE RESTRICT,

    CONSTRAINT chk_detalle_repuesto_cantidad
        CHECK (cantidad > 0),

    CONSTRAINT chk_detalle_repuesto_precio
        CHECK (precio_aplicado >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
