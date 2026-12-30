import os
from datetime import datetime, timedelta
from flask import Flask, render_template, redirect, session, sessions, url_for, Blueprint, jsonify
from flask.cli import load_dotenv
from flask_cors import CORS
from extensions import db
import psycopg2
from urllib.parse import quote_plus

load_dotenv()

PG_USER = os.getenv("pg_user")
PG_PASSWORD = os.getenv("pg_password")
PG_HOST = os.getenv("pg_host")
PG_PORT = os.getenv("pg_port")
PG_DATABASE = os.getenv("pg_database")

user = f"{PG_USER}.lnddoslheczvndurigxr"
password = quote_plus(PG_PASSWORD or "")
DATABASE_URL = (
    f"postgresql+psycopg2://{user}:{password}@{PG_HOST}:{PG_PORT}/{PG_DATABASE}"
    "?sslmode=require"
)

app = Flask(
    __name__,
    template_folder='templates',
    static_folder='static'
)

app.secret_key = os.getenv('SECRET_KEY')

app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(minutes=10)

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

CORS(app, resources={r"/*": {"origins": "*"}})

def _init_db_if_enabled(app, db):
    auto_create = os.getenv("AUTO_CREATE_TABLES", "true").strip().lower() == "true"
    if not auto_create:
        return

    with app.app_context():
        # Asegura que SQLAlchemy registre McUser y el resto de entidades
        import models  # noqa: F401
        db.create_all()

db.init_app(app)
app.app_context().push()

_init_db_if_enabled(app, db)


from routes import main_api, auth_view, auth_api, mc_users_api

app.register_blueprint(main_api)
app.register_blueprint(auth_view, url_prefix="/auth")
app.register_blueprint(auth_api, url_prefix="/api/auth")
app.register_blueprint(mc_users_api, url_prefix="/api/users")

if __name__ == "__main__":
    with app.app_context():
        from models import *
        db.create_all()
    
    app.run(
        debug=True, 
        host="0.0.0.0"
    )