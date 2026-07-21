from app import create_app
from app.database import db
from app.models.user import User

app = create_app()

with app.app_context():
    admin = User.query.filter_by(name="Administrador").first() #Consulta si existe "Administrador" en la db 

    if not admin:
        admin = User(
            name="Administrador",
            pin="1234",
            role="ADMIN",
            active=True
            )
        db.session.add(admin)
        db.session.commit()

        print("Administrador creado")
    else:
        print("El administrador ya existe")