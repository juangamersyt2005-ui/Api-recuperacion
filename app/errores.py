class ErrorApi(Exception):
    """Error que se devuelve con un código HTTP conocido."""

    def __init__(self, mensaje, codigo=400):
        super().__init__(mensaje)
        self.mensaje = mensaje
        self.codigo = codigo
