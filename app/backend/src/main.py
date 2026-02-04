from flask import Flask
from .config import DevConfig
from .db.connection import close_db
from .db.init_db import init_db

from .modules.auth.routes import bp as auth_bp
from .modules.tasks.routes import bp as tasks_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(DevConfig)

    # blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(tasks_bp)

    # teardown db
    app.teardown_appcontext(close_db)

    @app.cli.command("init-db")
    def _init_db_cmd():
        init_db()
        print("DB initialized.")

    return app

def main():
    app = create_app()
    # init db on boot (week1 convenience)
    with app.app_context():
        init_db()

    app.run(host="0.0.0.0", port=5000, debug=app.config["DEBUG"])

if __name__ == "__main__":
    main()
