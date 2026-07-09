from flask import Blueprint, render_template, request
#Blueprint es un organizador de rutas
#render_template sirve para mostrar paginas HTML
#request representa la peticiòn que llega desde el navegador

auth = Blueprint("auth", __name__) #se crea un grupo de rutas, de nombre "main"

#@auth.route("/") #define la direcciòn de internet. "/" significa la pagina de inicio
@auth.route("/", methods=["GET", "POST"]) #la ruta acepta los mètodos GET y POS
def login(): #es la funciòn de python. Se ejecuta al visitar la raiz. Actua como el buscador de la raiz

    if request.method == "POST": #Validamos si la peticiòn es POST
        usuario_id = request.form.get("user") #get si el dato no existe devuelve None en lugar de lanzar una excepcion
        pin = request.form.get("pin") # []

        print("=" * 40)
        print("Login Recibido")
        print(f"usuario ID: {usuario_id}")
        print(f"PIN: {pin}")
        print("=" * 40)

        return render_template("dashboard.html")    
        #envia la respuesta al usuario. busca el archivo llamado dashboard.py
        # muestra la pantalla de inicio de sesiòn
    
    #Si la peticiòn es GET, mostrar el login
    return render_template("login.html")