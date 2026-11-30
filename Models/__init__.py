from Models.cliente import Cliente
from Models.detalle_repuesto import DetalleRepuesto
from Models.detalle_servicio import DetalleServicio
from Models.mecanico import Mecanico
from Models.motocicleta import Motocicleta
from Models.orden import Orden
from Models.repuesto import Repuesto
from Models.servicio import Servicio


MODELOS = {
    modelo.recurso: modelo
    for modelo in (
        Cliente, Motocicleta, Mecanico, Orden, Servicio, Repuesto,
        DetalleServicio, DetalleRepuesto,
    )
}
RECURSOS = {
    nombre: modelo.configuracion() for nombre, modelo in MODELOS.items()
}

__all__ = ["MODELOS", "RECURSOS"]
