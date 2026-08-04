from app import create_app
from app.database import db
from app.models.user import User

app = create_app()

with app.app_context():

    usuarios = [
        {"name": "Administrador", "pin": "1234", "role": "ADMIN"},
        {"name": "Juan", "pin": "1111", "role": "CAJERO"},
        {"name": "Maria", "pin": "2222", "role": "CAJERO"},
        {"name": "Carlos", "pin": "3333", "role": "SUPERVISOR"},
        {"name": "Ana", "pin": "4444", "role": "CAJERO"}
    ]
    
    for dato in usuarios:
        usuario = User.query.filter_by(name=dato["name"]).first()

        if usuario:
            print(f'{dato["name"]} ya existe')
        else:
            nuevo_usuario = User(
                name=dato["name"],
                pin=dato["pin"],
                role=dato["role"],
                active=True
            )
            db.session.add(nuevo_usuario)
            print(f'{dato["name"]} creado correctamente')
    
    db.session.commit()
    print("\nProceso terminado correctamente")