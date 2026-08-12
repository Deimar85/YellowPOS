from app import create_app
from app.database import db

from app.models.user import User
from app.models.product import Product
from app.models.inventory import Inventory

app = create_app()

with app.app_context():
    db.create_all() # Cuando se ejecuta esta línea, SQLAlchemy no busca todos los modelos del proyecto.
    #solo crea las tablas de los modelos que ya fueron cargados en memoria mediante un import
    print("Tablas creadas correctamente")