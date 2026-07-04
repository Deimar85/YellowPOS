from flask import Flask
from config import Config #toda la configuraciòn de la aplicacion esta en config.py
from app.database import db #ve a la carpeta database, abre el archivo __init__.py y trae el objeto db

def create_app():
    app = Flask(__name__)

    #Configuracion
    app.config.from_object(Config)

    #Inicializar SQLAlchemy
    db.init_app(app) #de este momento, esta instancia de SQLAlchemy trabajarà con la aplicaciòn Flask

    #Base de Datos
    #login
    #Extensiones
    #Seguridad

    @app.route("/")
    def index():
        return "<h1>Bienvenido a YellowPOS</h1>"
    
    
    return app #este return entrega la aplicaciòn a run.py