from aplicacion.extensiones import db

class Usuario(db.Model):

    __tablename__ = "usuarios"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(150),
        nullable=False,
        unique=True
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    rol = db.Column(
        db.Enum("CLIENTE", "ADMIN", name="rol_usuario"),
        nullable=False,
        default="CLIENTE"
    )

    telefono = db.Column(
        db.String(20),
        nullable=True
    )

    activo = db.Column(
        db.Boolean,
        nullable=False,
        default=True
    )

    creado_en = db.Column(
        db.DateTime,
        nullable=True,
        server_default=db.func.current_timestamp()
    )

    # Relaciones
    direcciones = db.relationship(
        "Direccion",
        back_populates="usuario"
    )

    ventas = db.relationship(
        "Venta",
        back_populates="cliente"
    )

    def __repr__(self):
        return f"<Usuario {self.id}: {self.email}>"
