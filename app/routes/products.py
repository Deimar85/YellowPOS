from flask import Blueprint, render_template, request, redirect, url_for
from app.database import db
from app.models.product import Product #importa el modelo, asi podemos consultar la tabla products

#Creamos Blueprint, será el encargado de todas las rutas de productos
products = Blueprint("products", __name__)

#Consultar los productos en la DB y mostrarlos en products.html
@products.route("/products")
def index():
    productos = Product.query.order_by(Product.name).all() # igual a select * from products order by name

    return render_template("products.html", productos = productos)
    #envío a la plantilla. Se envia la lista completa de productos a jinja

#Ruta y Función para crear el nuevo producto
@products.route("/products/new", methods=["GET", "POST"])
def new_product():
    
    #Cuando llega un POST:
    #1. Lee los datos
    if request.method == "POST":
        code = request.form.get("code") #code es la variable, "code" es el nombre del campo en el formulario
        name = request.form.get("name")
        category = request.form.get("category")
        price = request.form.get("price")
        stock = request.form.get("stock")

        #Validar si el código ya existe:
        producto = Product.query.filter_by(code=code).first()

        if producto:
            return render_template("new_product.html", error="Ya existe un producto con ese código")
            #si encuentra un producto con el mismo código, vuelve al formulario y muestra el mensaje.

        #Las variables del archivo app/models/product.py class Product serán igualadas a las variables anteriores
        #2. Crear el objeto:
        nuevo_producto = Product(
            code=code,
            name=name,
            category=category,
            price=price,
            stock=stock,
            active=True
        )

        #agregamos la variable producto a la tabla
        #3. Guardar
        db.session.add(nuevo_producto)
        #insertamos en la tabla
        db.session.commit()

        #4. vuelve al listado
        return redirect(url_for("products.index"))
    
    #Cuando llega un GET, simplemente muestra el formulario:
    return render_template("new_product.html")


#Ruta y función para editar un producto
@products.route("/products/edit/<int:product_id>", methods=["GET", "POST"])
def edit_product(product_id):

    producto = Product.query.get_or_404(product_id)

    if request.method == "POST":
        code = request.form.get("code")
        name = request.form.get("name")
        category = request.form.get("category")
        price = request.form.get("price")
        stock = request.form.get("stock")

        #Validar que el código no pertenezca a otro producto
        existente = Product.query.filter_by(code=code).first()

        if existente and existente.id != producto.id:
            return render_template(
                "edit_product.html",
                producto=producto,
                error="Ya existe otro producto con ese código."
                )
        
        #Si el código no existe, actualiza el objeto
        producto.code = code
        producto.name = name
        producto.category = category
        producto.price = price
        producto.stock = stock

        #Guarda en Postgres
        db.session.commit()

        #Vuelve al listado
        return redirect(url_for("products.index"))

    return render_template("edit_product.html", producto=producto)
    #render_template: función de Flask que busca un archivo HTML dentro de la carpeta de plantillas (templates) para mostrarlo al usuario.
    #"edit_product.html": nombre del archivo visual que se va a abrir en el navegador.
    # producto=producto: Envía los datos del producto a la página HTML para que el usuario pueda verlos y editarlos en los formularios

#Ruta y función para Activar y Desactivar un producto
@products.route("/products/toggle/<int:product_id>")
def toggle_product(product_id):

    producto = Product.query.get_or_404(product_id)
    
    producto.active = not producto.active

    db.session.commit()

    return redirect(url_for("products.index"))
