from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from aplicacion.configuracion import Configuracion
from aplicacion.extensiones import db


def crear_aplicacion():
    app = Flask(__name__)

    app.json.ensure_ascii = False
    app.config.from_object(Configuracion)

    CORS(app)
    JWTManager(app)

    db.init_app(app)

    from aplicacion.rutas.estado import rutas_estado

    app.register_blueprint(rutas_estado)

    return app