
from aplicacion.extensiones import db


class Producto(db.Model):

    __tablename__ = "productos"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    sku_base = db.Column(
        db.String(20),
        nullable=False,
        unique=True
    )

    nombre = db.Column(
        db.String(120),
        nullable=False
    )

    categoria = db.Column(
        db.String(80),
        nullable=False
    )

    precio = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    activo = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.true()
    )

    creado_en = db.Column(
        db.TIMESTAMP,
        nullable=True,
        server_default=db.func.current_timestamp()
    )

    # Relaciones
    variantes = db.relationship(
        "Variante",
        back_populates="producto"
    )

    recetas = db.relationship(
        "Receta",
        back_populates="producto"
    )

    def __repr__(self):
        return f"<Producto {self.id}: {self.nombre}>"
