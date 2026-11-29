
from aplicacion.extensiones import db


class Pago(db.Model):

    __tablename__ = "pagos"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    venta_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "ventas.id",
            name="fk_pagos_venta",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False,
        unique=True
    )

    metodo = db.Column(
        db.Enum(
            "TARJETA_SIMULADA",
            "EFECTIVO_SIMULADO"
        ),
        nullable=False
    )

    monto = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    estado = db.Column(
        db.String(30),
        nullable=False
    )

    referencia_simulada = db.Column(
        db.String(100),
        nullable=True
    )

    fecha = db.Column(
        db.TIMESTAMP,
        nullable=True,
        server_default=db.func.current_timestamp()
    )

    # Relaciones
    venta = db.relationship(
        "Venta",
        back_populates="pago"
    )

    def __repr__(self):
        return f"<Pago {self.id}: {self.estado}>"
