
from aplicacion.extensiones import db


class Proveedor(db.Model):

    __tablename__ = "proveedores"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    nombre = db.Column(
        db.String(120),
        nullable=False
    )

    contacto = db.Column(
        db.String(100),
        nullable=True
    )

    telefono = db.Column(
        db.String(20),
        nullable=True
    )

    email = db.Column(
        db.String(150),
        nullable=True
    )

    activo = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.true()
    )

    def __repr__(self):
        return f"<Proveedor {self.id}: {self.nombre}>"
