from app import create_app, db
app = create_app()

# Crear tablas automáticamente si no existen
with app.app_context():
    db.create_all()
