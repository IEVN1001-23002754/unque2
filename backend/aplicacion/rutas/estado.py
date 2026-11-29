from flask import Blueprint, jsonify
from sqlalchemy import text

from aplicacion.extensiones import db

rutas_estado = Blueprint(
    "estado",
    __name__,
    url_prefix="/api"
)


@rutas_estado.route("/estado", methods=["GET"])
def consultar_estado():

    return jsonify({
        "correcto": True,
        "mensaje": "El servidor de UNIQUE funciona correctamente",
        "sistema": "UNIQUE",
        "estado": "Activo"
    }), 200


@rutas_estado.route("/prueba-bd", methods=["GET"])
def probar_base_datos():

    try:
        resultado = db.session.execute(
            text("SELECT DATABASE()")
        ).scalar()

        return jsonify({
            "correcto": True,
            "mensaje": "Conexión con MySQL exitosa",
            "base_datos": resultado
        }), 200

    except Exception as error:

        db.session.rollback()

        return jsonify({
            "correcto": False,
            "mensaje": "No se pudo conectar con MySQL",
            "error": str(error)
        }), 500
