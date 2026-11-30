from typing import Any, ClassVar, Mapping


class ModeloRecurso:
    """Representación serializable de un registro de una tabla del taller."""

    recurso: ClassVar[str]
    tabla: ClassVar[str]
    id: ClassVar[str]
    campos: ClassVar[tuple[str, ...]]
    requeridos: ClassVar[tuple[str, ...]]
    tipos: ClassVar[dict[str, str]]

    def __init__(self, valores: Mapping[str, Any]):
        permitidos = (self.id, *self.campos)
        self._valores = {
            campo: valores[campo] for campo in permitidos if campo in valores
        }

    @classmethod
    def desde_registro(cls, valores: Mapping[str, Any]):
        return cls(valores)

    def to_dict(self) -> dict[str, Any]:
        return dict(self._valores)

    @classmethod
    def configuracion(cls) -> dict[str, Any]:
        return {
            "tabla": cls.tabla,
            "id": cls.id,
            "campos": list(cls.campos),
            "requeridos": list(cls.requeridos),
            "tipos": dict(cls.tipos),
        }
