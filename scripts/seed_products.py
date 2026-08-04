from app import create_app
from app.database import db
from app.models.product import Product

app = create_app()

with app.app_context():

    productos = [
        {
            "code": "1001",
            "name": "Arroz Diana 1kg",
            "category": "Granos",
            "price": 5200,
            "stock": 50
        },
        {
            "code": "1002",
            "name": "Aceite Premier",
            "category": "Aceites",
            "price": 14500,
            "stock": 20
        },
        {
            "code": "1003",
            "name": "Azucar Manuelita",
            "category": "Abarrotes",
            "price": 4100,
            "stock": 35
        },
        {
            "code": "1004",
            "name": "Frijol Cargamanto",
            "category": "Granos",
            "price": 7800,
            "stock": 25
        },
        {
            "code": "1005",
            "name": "lentejas",
            "category": "Granos",
            "price": 6200,
            "stock": 30
        },
        {
            "code": "1006",
            "name": "Sal Refisal",
            "category": "Abarrotes",
            "price": 2200,
            "stock": 40
        }
    ]

    for dato in productos:

        producto = Product.query.filter_by(code=dato["code"]).first()

        if producto:
            print(f'{dato["name"]} ya existe')

        else:

            nuevo_producto = Product(

                code=dato["code"],
                name=dato["name"],
                category=dato["category"],
                price=dato["price"],
                stock=dato["stock"],
                active=True
            )
            db.session.add(nuevo_producto)
    
    db.session.commit()

    print("Productos creados correctamente")