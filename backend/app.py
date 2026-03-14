import os
from flask import Flask, jsonify, send_from_directory
from .config import config
from .extensions import db, migrate, cors

# importar modelos para que SQLAlchemy los registre
from .models.usuario import Usuario
from .models.torneo import Torneo
from .models.equipo import Equipo
from .models.jugador import Jugador
from .models.partido import Partido, Gol, Tarjeta, JugadorPartido

# importar blueprints
from .routes.auth import auth_bp
from .routes.torneos import torneos_bp
from .routes.equipos import equipos_bp
from .routes.jugadores import jugadores_bp
from .routes.partidos import partidos_bp
from .routes.tabla import tabla_bp
from .routes.estadisticas import estadisticas_bp


def create_app(env=None):
    app = Flask(
        __name__,
        static_folder="../frontend",
        static_url_path=""
    )

    env = env or os.getenv("FLASK_ENV", "development")
    app.config.from_object(config.get(env, config["default"]))

    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(torneos_bp, url_prefix="/api/torneos")
    app.register_blueprint(equipos_bp, url_prefix="/api/equipos")
    app.register_blueprint(jugadores_bp, url_prefix="/api/jugadores")
    app.register_blueprint(partidos_bp, url_prefix="/api/partidos")
    app.register_blueprint(tabla_bp, url_prefix="/api/tabla")
    app.register_blueprint(estadisticas_bp, url_prefix="/api/estadisticas")

    @app.route("/")
    def home():
        return send_from_directory(app.static_folder, "index.html")

    @app.route("/api/health")
    def health():
        return jsonify({"status": "ok", "app": "Kairos AG"}), 200

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)