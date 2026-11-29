
from aplicacion.extensiones import db


class VentaDetalle(db.Model):

    __tablename__ = "venta_detalle"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    venta_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "ventas.id",
            name="fk_detalle_venta",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
    )

    variante_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "variantes.id",
            name="fk_detalle_variante",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
    )

    cantidad = db.Column(
        db.Integer,
        nullable=False
    )

    precio_unitario = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    subtotal = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    # Relaciones
    venta = db.relationship(
        "Venta",
        back_populates="detalles"
    )

    variante = db.relationship(
        "Variante",
        back_populates="detalles_venta"
    )

    def __repr__(self):
        return f"<VentaDetalle {self.id}>"
