
from aplicacion.extensiones import db


class Envio(db.Model):

    __tablename__ = "envios"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    venta_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "ventas.id",
            name="fk_envios_venta",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False,
        unique=True
    )

    direccion_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "direcciones.id",
            name="fk_envios_direccion",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
    )

    codigo_postal = db.Column(
        db.CHAR(5),
        nullable=False
    )

    estado = db.Column(
        db.Enum(
            "PENDIENTE",
            "ENVIADO",
            "ENTREGADO"
        ),
        nullable=False,
        default="PENDIENTE",
        server_default="PENDIENTE"
    )

    numero_guia = db.Column(
        db.String(80),
        nullable=True
    )

    fecha_estimada = db.Column(
        db.Date,
        nullable=True
    )

    # Relaciones
    venta = db.relationship(
        "Venta",
        back_populates="envio"
    )

    direccion = db.relationship(
        "Direccion",
        back_populates="envios"
    )

    def __repr__(self):
        return f"<Envio {self.id}: {self.estado}>"
