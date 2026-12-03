from flask import jsonify, Blueprint, request
from functools import wraps
from utils.jwt_utils import decode_token
import jwt

auth_api = Blueprint("auth_api", __name__)

def require_jwt(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "Falta cabecera Authorization Bearer"}), 401

        raw_token = auth_header.removeprefix("Bearer ").strip()
        try:
            payload = decode_token(raw_token)
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token expirado"}), 401
        except (ValueError, jwt.PyJWTError):
            return jsonify({"error": "Token inválido"}), 401

        return f(payload, *args, **kwargs)

    return wrapper

@auth_api.route("/register", methods=["POST"])
def register():
    # Aquí iría la lógica para registrar un nuevo usuario
    return jsonify({"message": "Registro de usuario exitoso"}), 201

@auth_api.route("/login", methods=["POST"])
def login():
    return jsonify({"message": "Inicio de sesión exitoso"}), 200