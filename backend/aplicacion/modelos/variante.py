
from aplicacion.extensiones import db


class Variante(db.Model):

    __tablename__ = "variantes"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    producto_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "productos.id",
            name="fk_variantes_producto",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
    )

    sku = db.Column(
        db.String(50),
        nullable=False,
        unique=True
    )

    color = db.Column(
        db.String(50),
        nullable=False
    )

    talla = db.Column(
        db.String(10),
        nullable=False
    )

    stock = db.Column(
        db.Integer,
        nullable=False,
        default=0,
        server_default="0"
    )

    activo = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.true()
    )

    # Relaciones
    producto = db.relationship(
        "Producto",
        back_populates="variantes"
    )

    detalles_venta = db.relationship(
        "VentaDetalle",
        back_populates="variante"
    )

    producciones = db.relationship(
        "Produccion",
        back_populates="variante"
    )

    mermas = db.relationship(
        "Merma",
        back_populates="variante"
    )

    def __repr__(self):
        return f"<Variante {self.sku}>"
