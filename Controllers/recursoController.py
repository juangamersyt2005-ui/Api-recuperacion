from flask import jsonify, request


class recursoController:
    servicio = None

    @classmethod
    def show(cls):
        return jsonify(datos=cls.servicio.show()), 200

    @classmethod
    def get(cls, registro_id):
        return jsonify(datos=cls.servicio.get(registro_id)), 200

    @classmethod
    def add(cls):
        registro = cls.servicio.add(request.get_json(silent=True))
        return jsonify(mensaje="Registro creado correctamente.", datos=registro), 200

    @classmethod
    def update(cls, registro_id):
        registro = cls.servicio.update(
            registro_id, request.get_json(silent=True)
        )
        return jsonify(
            mensaje="Registro actualizado correctamente.", datos=registro
        ), 200

    @classmethod
    def delete(cls, registro_id):
        return jsonify(cls.servicio.delete(registro_id)), 200
