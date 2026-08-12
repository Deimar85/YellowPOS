from flask import Blueprint, render_template, request, redirect, url_for
from app.database import db
from app.models.inventory import Inventory #importa el modelo, asi podemos consultar el producto
from app.models.product import Product


#Creamos el Blueprint, encargado de todas las rutas del producto
inventory = Blueprint("inventory", __name__)

@inventory.route("/inventory")
def index():
    
    inventarios = Inventory.query.order_by(Inventory.id).all()

    return render_template("inventory.html", inventarios=inventarios)
    #Envio de la plantilla. Se envia la lsita de inventario a jinja

#Creamos la ruta /inventory/new
@inventory.route("/inventory/new", methods=["GET", "POST"])
def new_inventory():

    productos = Product.query.filter_by(active=True).order_by(Product.name).all()

    if request.method == "POST":
        product_id = request.form.get("product_id")
        stock = request.form.get("stock")

        #Realizaremos la busqueda para saber si ya esxiste el inventario, antes de crear el objeto Inventory
        inventario_existente = Inventory.query.filter_by(product_id=product_id).first()

        if inventario_existente:
            return render_template(
                "new_inventory.html",
                productos=productos,
                error="Este producto ya tiene un registro de inventario."
                )
        
        #Creamos el objeto Inventory
        nuevo_inventario = Inventory(product_id=product_id, stock=stock)

        db.session.add(nuevo_inventario) #Guarda el objeto en la db
        db.session.commit() #Confirma la operación en PostgreSQL

        return redirect(url_for("inventory.index"))#vuelve a la pagina principal de Inventario

    return render_template("new_inventory.html", productos=productos)

#Ruta y función para Editar Inventario
@inventory.route("/inventory/edit/<int:id>", methods=["GET", "POST"])
def edit_inventory(id):

    #Busca un registro en la db usando el id, si lo encuentra lo guarda en la variable inventario,
    #si no lo encuentra error 404(no encontrado)
    inventario = Inventory.query.get_or_404(id)

    if request.method == "POST":

        stock = request.form.get("stock")

        print("Editando inventario")
        print(f"ID: {inventario.id}")
        print(f"producto: {inventario.product.name}")
        print(f"Stock actual: {inventario.stock}")

        inventario.stock = stock #Cambia el atributo del objeto Inventory

        db.session.commit() # Guarda los cambios en postreSQL

        print("Inventario actualizado correctamente")

        return redirect(url_for("inventory.index")) #Nos devuelve a la tabla de inventario

    return render_template("edit_inventory.html", inventario=inventario)

#Ruta y función para Activar y Desactivar un producto de inventario
@inventory.route("/inventory/toggle/<int:id>")
def toggle_inventory(id):

    inventario = Inventory.query.get_or_404(id)

    inventario.active = not inventario.active #Cambia el estado, si esta True lo pasa a False

    db.session.commit()

    return redirect(url_for("inventory.index"))