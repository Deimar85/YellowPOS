from flask import Blueprint, render_template, request
#Blueprint es un organizador de rutas
#render_template sirve para mostrar paginas HTML
#request representa la peticiòn que llega desde el navegador
from app.models.user import User

auth = Blueprint("auth", __name__) #se crea un grupo de rutas, de nombre "main"

#@auth.route("/") #define la direcciòn de internet. "/" significa la pagina de inicio
@auth.route("/", methods=["GET", "POST"]) #la ruta acepta los mètodos GET y POS
def login(): #es la funciòn de python. Se ejecuta al visitar la raiz. Actua como el buscador de la raiz

    #Obtiene los usuarios activos, ordena alfabeticamente. Los devuelve en una lista
    usuarios = User.query.filter_by(active=True).order_by(User.name).all() #Consulta para llenar el <Select>

    if request.method == "POST": #Validamos si la peticiòn es POST

        usuario_id = request.form.get("user") #get si el dato no existe devuelve None en lugar de lanzar una excepcion
        pin = request.form.get("pin")

        usuario = User.query.filter_by(id=usuario_id, active=True).first() #Consulta para validar el login

        if not usuario:
            return render_template("login.html", error="Usuario no existe o está inactivo", usuarios=usuarios)

        if usuario.pin != pin: #pin guardado en PostgreSQL vs PIN digitado
            return render_template("login.html", error="PIN incorrecto", usuarios=usuarios)

        print("=" * 40)
        print("Login Correcto")
        print(f"usuario: {usuario.name}")
        print(f"Rol: {usuario.role}")
        print("=" * 40)

        return render_template("dashboard.html", usuario=usuario)    
        #envia la respuesta al usuario. busca el archivo llamado dashboard.py
        # muestra la pantalla de inicio de sesiòn
    
    #Si la peticiòn es GET, mostrar el login
    return render_template("login.html", usuarios=usuarios)