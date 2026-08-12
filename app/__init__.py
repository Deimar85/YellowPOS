from flask import Flask
from config import Config #toda la configuraciòn de la aplicacion esta en config.py
from app.database import db #ve a la carpeta database, abre el archivo __init__.py y trae el objeto db
from app.models.user import User


def create_app():
    app = Flask(__name__)

    #Configuracion
    app.config.from_object(Config)

    #Inicializar SQLAlchemy
    db.init_app(app) #desde este momento, esta instancia de SQLAlchemy trabajarà con la aplicaciòn Flask


    #login
    #Extensiones
    #Seguridad

    #---------------------Rutas: ----------------------------------
    # cambio de:
    #@app.route("/")
    #def index():
        #return "<h1>Bienvenido a YellowPOS</h1>"
    
    #cambio a:
    from app.routes.auth import auth
    from app.routes.users import users
    from app.routes.products import products
    from app.routes.inventory import inventory

    app.register_blueprint(auth) #registrar Blueprint autenticación
    app.register_blueprint(users) #registrar Blueprint usuarios
    app.register_blueprint(products) #registrar Blueprint productos
    app.register_blueprint(inventory) #registrar Blueprint inventario
    
    
    return app #este return entrega la aplicaciòn a run.py
