from flask import Blueprint, jsonify
from flask_swagger_ui import get_swaggerui_blueprint

from app.documentacion import crear_documentacion


openapi_bp = Blueprint("openapi", __name__)


@openapi_bp.get("/openapi.json")
def openapi():
    return jsonify(crear_documentacion())


swaggerui_bp = get_swaggerui_blueprint(
    "/docs",
    "/openapi.json",
    config={"app_name": "API del Taller de Motocicletas"},
)
