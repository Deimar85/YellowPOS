#render_template = muestra html. request= lee la información enviada desde el formulario
#redirect= sirve para enviar al usuario a otra pagina. url_for= genera la direccion de esa pagina
from flask import Blueprint, render_template, request, redirect, url_for
from app.database import db
from app.models.user import User #importamos el modelo User

users = Blueprint("users", __name__)

@users.route("/users")
def index():

    usuarios = User.query.order_by(User.id).all() #Consulta la tabla y ordena por id
    print("="*40)

    for usuario in usuarios:
        print(usuario.id, usuario.name, usuario.role)

    return render_template("users.html", usuarios=usuarios)

# GET el navegador solicita y muestra el formulario con los datos actuales del usuario
# POST el navegador cuando el usuario envia el formulario, envia sus datso actualizados de vuelta al servidor
@users.route("/users/edit/<int:id>", methods=["GET", "POST"])
def edit_user(id):

    usuario = User.query.get_or_404(id)

    if request.method == "POST":
        #Leer los datos enviados por el formulario
        nombre = request.form.get("name")
        pin = request.form.get("pin")
        rol = request.form.get("role")

        #Validar si el pin ingresado pertenece a otro usuario
        usuario_pin = User.query.filter_by(pin=pin).first() # Consultar la db y filtra por pin

        if usuario_pin and usuario_pin.id != usuario.id:
            return render_template("edit_user.html", usuario=usuario, error="Ese PIN ya está registrado.")

        print("="*40)
        print(nombre, " ",pin, " ", rol)
        print("="*40)

        #Actualizar el objeto
        usuario.name = nombre
        usuario.pin = pin
        usuario.role = rol

        #Guardar en PostreSQL
        db.session.commit()

        #Regresar al listado
        return redirect(url_for("users.index"))

    return render_template("edit_user.html", usuario=usuario)

#Ruta para Activar y Desactivar usuarios
@users.route("/users/toggle/<int:id>") # Es una ruta dinamica. Si id=5 Flask generará /user/toogle/5
def toggle_user(id):

    usuario = User.query.get_or_404(id) #Busca usuario, si no existe genera 404

    usuario.active = not usuario.active #si usuario Activo lo pasa a no activo y viceversa

    db.session.commit() #Guarda en PostgreSQL

    return redirect(url_for("users.index"))

@users.route("/users/new", methods=["GET", "POST"]) #Se crea una nueva ruta. Esta será para crear un nuevo usuario(+ Nuevo Usuario)
def new_user():

    if request.method == "POST":
        nombre = request.form.get("name")
        pin = request.form.get("pin")
        rol = request.form.get("role")

        #Validar si el pin tiene 4 caracteres
        if len(pin) != 4:
            return render_template("new_user.html", error="El pin debe tener 4 digitos.")
        
        #Validar si el pin ya existe
        usuario_pin = User.query.filter_by(pin=pin).first()
        if usuario_pin:
            return render_template("new_user.html", error="Ese PIN ya esta registrado.")
        
        nuevo_usuario = User(
            name=nombre,
            pin=pin,
            role=rol,
            active=True
        )

        db.session.add(nuevo_usuario)
        db.session.commit()
    
        return redirect(url_for("users.index"))
    
    return render_template("new_user.html")