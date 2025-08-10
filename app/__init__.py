from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf import CSRFProtect
from .security import apply_security_headers
import os

# Extensiones
csrf = CSRFProtect()
db = SQLAlchemy()
login_manager = LoginManager()

def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)

    # Configuración básica
    os.makedirs(app.instance_path, exist_ok=True)

    # Cargar config de entorno o fallback seguro
    app.config.from_mapping(
        SECRET_KEY=os.getenv("SECRET_KEY", "change-this-in-prod"),
        SQLALCHEMY_DATABASE_URI=os.getenv("DATABASE_URL", f"sqlite:///{os.path.join(app.instance_path, 'taskflow.db')}"),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        REMEMBER_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        # En producción detrás de TLS/Reverse proxy marcar Secure=True
        SESSION_COOKIE_SECURE=os.getenv("SESSION_COOKIE_SECURE", "False") == "True",
    )

    if test_config:
        app.config.update(test_config)

    # Inicializar extensiones
    csrf.init_app(app)
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    # Blueprints
    from .auth import auth_bp
    from .tasks import tasks_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(tasks_bp)

    # Seguridad: headers
    apply_security_headers(app)

    # Healthcheck
    @app.get("/health")
    def health():
        return {"status": "ok"}, 200

    return app
