from flask import Blueprint, request


def crear_blueprint(nombre, controlador):
    blueprint = Blueprint(nombre, __name__)

    @blueprint.route("/", methods=["GET", "POST"], strict_slashes=False)
    def lista_o_crea():
        if request.method == "POST":
            return controlador.add()
        return controlador.show()

    @blueprint.route(
        "/<int:registro_id>", methods=["GET", "PUT", "DELETE"]
    )
    def registro(registro_id):
        if request.method == "GET":
            return controlador.get(registro_id)
        if request.method == "PUT":
            return controlador.update(registro_id)
        return controlador.delete(registro_id)

    return blueprint
