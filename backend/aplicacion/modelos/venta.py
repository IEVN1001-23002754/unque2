
from aplicacion.extensiones import db


class Venta(db.Model):

    __tablename__ = "ventas"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    folio = db.Column(
        db.String(30),
        nullable=False,
        unique=True
    )

    cliente_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "usuarios.id",
            name="fk_ventas_cliente",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
    )

    direccion_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "direcciones.id",
            name="fk_ventas_direccion",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
    )

    fecha = db.Column(
        db.TIMESTAMP,
        nullable=True,
        server_default=db.func.current_timestamp()
    )

    subtotal = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    costo_envio = db.Column(
        db.Numeric(10, 2),
        nullable=False,
        default=0,
        server_default="0.00"
    )

    total = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    estado_pago = db.Column(
        db.Enum(
            "PAGADO",
            "PENDIENTE",
            "CANCELADO"
        ),
        nullable=False,
        default="PENDIENTE",
        server_default="PENDIENTE"
    )

    estado_pedido = db.Column(
        db.Enum(
            "CONFIRMADO",
            "EN_PREPARACION",
            "ENVIADO",
            "ENTREGADO",
            "CANCELADO"
        ),
        nullable=False,
        default="CONFIRMADO",
        server_default="CONFIRMADO"
    )

    # Relaciones
    cliente = db.relationship(
        "Usuario",
        back_populates="ventas"
    )

    direccion = db.relationship(
        "Direccion",
        back_populates="ventas"
    )

    detalles = db.relationship(
        "VentaDetalle",
        back_populates="venta"
    )

    pago = db.relationship(
        "Pago",
        back_populates="venta",
        uselist=False
    )

    envio = db.relationship(
        "Envio",
        back_populates="venta",
        uselist=False
    )

    def __repr__(self):
        return f"<Venta {self.folio}>"
