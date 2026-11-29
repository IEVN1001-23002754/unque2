
from aplicacion.extensiones import db


class Produccion(db.Model):

    __tablename__ = "produccion"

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

    variante_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "variantes.id",
            name="fk_produccion_variante",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
    )

    cantidad = db.Column(
        db.Integer,
        nullable=False
    )

    estado = db.Column(
        db.Enum(
            "PENDIENTE",
            "EN_PROCESO",
            "TERMINADA"
        ),
        nullable=False,
        default="PENDIENTE",
        server_default="PENDIENTE"
    )

    fecha_creacion = db.Column(
        db.TIMESTAMP,
        nullable=True,
        server_default=db.func.current_timestamp()
    )
    
    fecha_cierre = db.Column(
        db.DateTime,
        nullable=True
    )

    # Relaciones
    variante = db.relationship(
        "Variante",
        back_populates="producciones"
    )

    def __repr__(self):
        return f"<Produccion {self.folio}: {self.estado}>"
