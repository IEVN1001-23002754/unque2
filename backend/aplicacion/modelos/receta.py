
from aplicacion.extensiones import db


class Receta(db.Model):

    __tablename__ = "recetas"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    producto_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "productos.id",
            name="fk_recetas_producto",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
    )

    material_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "materiales.id",
            name="fk_recetas_material",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
    )

    cantidad = db.Column(
        db.Numeric(12, 3),
        nullable=False
    )

    unidad = db.Column(
        db.String(20),
        nullable=False
    )

    # Relaciones
    producto = db.relationship(
        "Producto",
        back_populates="recetas"
    )

    material = db.relationship(
        "Material",
        back_populates="recetas"
    )

    def __repr__(self):
        return (
            f"<Receta producto={self.producto_id} "
            f"material={self.material_id}>"
        )
