
from aplicacion.extensiones import db


class Direccion(db.Model):

    __tablename__ = "direcciones"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "usuarios.id",
            name="fk_direcciones_usuario",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
    )

    calle = db.Column(
        db.String(150),
        nullable=False
    )

    numero = db.Column(
        db.String(20),
        nullable=False
    )

    colonia = db.Column(
        db.String(100),
        nullable=False
    )

    ciudad = db.Column(
        db.String(100),
        nullable=False
    )

    estado = db.Column(
        db.String(100),
        nullable=False
    )

    codigo_postal = db.Column(
        db.CHAR(5),
        nullable=False
    )

    referencia = db.Column(
        db.String(255),
        nullable=True
    )

    # Relaciones
    usuario = db.relationship(
        "Usuario",
        back_populates="direcciones"
    )

    ventas = db.relationship(
        "Venta",
        back_populates="direccion"
    )

    envios = db.relationship(
        "Envio",
        back_populates="direccion"
    )

    def __repr__(self):
        return f"<Direccion {self.id}: {self.calle}>"
