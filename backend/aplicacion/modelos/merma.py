
from aplicacion.extensiones import db


class Merma(db.Model):

    __tablename__ = "mermas"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    variante_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "variantes.id",
            name="fk_mermas_variante",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=True
    )

    material_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "materiales.id",
            name="fk_mermas_material",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=True
    )

    cantidad = db.Column(
        db.Numeric(12, 3),
        nullable=False
    )

    motivo = db.Column(
        db.String(255),
        nullable=False
    )

    fecha = db.Column(
        db.TIMESTAMP,
        nullable=True,
        server_default=db.func.current_timestamp()
    )

    # Relaciones
    variante = db.relationship(
        "Variante",
        back_populates="mermas"
    )

    material = db.relationship(
        "Material",
        back_populates="mermas"
    )

    def __repr__(self):
        return f"<Merma {self.id}: {self.motivo}>"
