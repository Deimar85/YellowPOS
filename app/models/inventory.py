from app.database import db

class Inventory(db.Model):

    __tablename__ = "inventory"

    #Columna Id
    id = db.Column(db.Integer, primary_key=True)

    #Columna Id producto
    product_id = db.Column(
        db.Integer,
        db.ForeignKey("products.id"),
        nullable=False,
        unique=True
    )

    #Columna stock
    stock = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    #Columna Activo
    active = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    # Relacionar los modelos Inventory y Product. Lo ubicamos aqui solo porque inventario depende del producto.
    product = db.relationship(
        "Product", # Clase del modelo relacionado
        backref="inventory", # Nombre del atributo que SQLAlchemy creará en Product
        uselist=False # La relación devuelve un único objeto(1 a 1)
    )
   
   