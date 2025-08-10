from app import create_app, db
from app.models import User

app = create_app()

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        # Usuario demo
        if not User.query.filter_by(email="demo@taskflow.local").first():
            u = User(email="demo@taskflow.local")
            u.set_password("Demo!2025")
            db.session.add(u)
            db.session.commit()
            print("Usuario demo creado: demo@taskflow.local / Demo!2025")
        else:
            print("Usuario demo ya existe")
