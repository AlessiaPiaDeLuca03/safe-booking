from flask import Flask

from app.main import main_bp
from app.auth import auth_bp
from app.admin import admin_bp

from app.database import (
    close_db,
    init_db,
    insert_default_roles
)


def create_app():

    app = Flask(__name__)

    app.config.from_object("config.Config")

    app.register_blueprint(main_bp)

    app.register_blueprint(auth_bp)

    app.register_blueprint(admin_bp)

    app.teardown_appcontext(close_db)

    with app.app_context():

        init_db()

        insert_default_roles()

    return app