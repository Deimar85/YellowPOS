from app.database import db

class User(db.Model): #Esta clase representa una tabla de PostgreSQL
    __tablename__ = "users" # La tabla se llamarà users
    id = db.Column(db.Integer, primary_key=True) # serà la llave primaria
    name = db.Column(db.String(100), nullable=False) # nombre del usuario 
    pin = db.Column(db.String(50), nullable=False) # Serà el PIN de ingreso 
    role = db.Column(db.String(50), nullable=False) # Define sus permisos ej. Administrador, cajero etc
    active = db.Column(db.Boolean, default=True) # permite desactivar un usuario sin eliminarlo
