import os
from datetime import datetime
from flask import Flask, render_template, redirect, session, sessions, url_for, Blueprint, jsonify
from flask.cli import load_dotenv
from flask_cors import CORS
from extensions import db
import psycopg2

load_dotenv()

DATABASE_URL = f"postgresql+psycopg2://{os.getenv('pg_user')}:{os.getenv('pg_password')}@{os.getenv('pg_host')}:{os.getenv('pg_port')}/{os.getenv('pg_database')}"

app = Flask(
    __name__,
    template_folder='templates',
    static_folder='static'
)

app.secret_key = os.getenv('SECRET_KEY')
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

CORS(app, resources={r"/*": {"origins": "*"}})

db.init_app(app)
app.app_context().push()


from routes import main_api, auth_view 

app.register_blueprint(main_api)
app.register_blueprint(auth_view, url_prefix="/auth")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(
        debug=True, 
        host="0.0.0.0"
    )