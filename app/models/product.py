from app.database import db

#Le dice a SQLAlchemy: esta clase representa la tabla products en la base de datos
class Product(db.Model):

    __tablename__ = "products" #nombre de la tabla:products

    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Numeric(10,2), nullable=False)
    stock = db.Column(db.Integer, default=0)
    active = db.Column(db.Boolean, default=True)