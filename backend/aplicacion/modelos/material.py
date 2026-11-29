
from aplicacion.extensiones import db


class Material(db.Model):

    __tablename__ = "materiales"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    codigo = db.Column(
        db.String(30),
        nullable=False,
        unique=True
    )

    nombre = db.Column(
        db.String(120),
        nullable=False
    )

    unidad_base = db.Column(
        db.String(20),
        nullable=False
    )

    stock = db.Column(
        db.Numeric(12, 3),
        nullable=False,
        default=0,
        server_default="0.000"
    )

    stock_minimo = db.Column(
        db.Numeric(12, 3),
        nullable=False,
        default=0,
        server_default="0.000"
    )

    costo_unitario = db.Column(
        db.Numeric(12, 2),
        nullable=False,
        default=0,
        server_default="0.00"
    )

    activo = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.true()
    )

    # Relaciones
    recetas = db.relationship(
        "Receta",
        back_populates="material"
    )

    mermas = db.relationship(
        "Merma",
        back_populates="material"
    )

    def __repr__(self):
        return f"<Material {self.codigo}: {self.nombre}>"
