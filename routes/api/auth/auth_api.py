from flask import jsonify, Blueprint, request
from functools import wraps
from utils.jwt_utils import decode_token
import service.auth_service as auth_service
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

@auth_api.post("/login")
def login():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({
            "message": "Datos mal intrucidos."
        }), 400
    
    username = data.get("username")
    passwd = data.get("passwd")
    
    if not username or username == "":
        return jsonify({
            "message": "Datos mal introducidos."
        }), 400
    
    if not passwd or passwd == "":
        return jsonify({
            "message": "Datos mal introducidos."
        }), 400
    
    if not auth_service.user_exists(username):
        return jsonify({
            "message": "Usuario no encontrado."
        }), 404
    
    if not auth_service.validate_login(username, passwd):
        return jsonify({
            "message": "Datos mal introducidos."
        }), 400
    
    token, jti, expires_at = auth_service.generate_jwt(username)
    
    return jsonify({
        "jti": jti,
        "token": token,
        "expires_at": expires_at
    }), 200


@auth_api.post("/new/token")
def new_token():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({
            "message": "Datos mal introducidos."
        }), 400
    
    username = data.get("username")
    last_token = data.get("token")
    
    if not username or username == "":
        return jsonify({
            "message": "Datos mal introducidos."
        }), 400
    
    if not last_token or last_token == "":
        return jsonify({
            "message": "Datos mal introducidos."
        }), 400
    
    if not auth_service.check_username_and_token(username, last_token):
        return jsonify({
            "message": "Token no encontrado."
        }), 404
    
    token, jti, expires_at = auth_service.generate_jwt(username)
    
    return jsonify({
        "jti": jti,
        "token": token,
        "expires_at": expires_at
    }), 200
    
    
    
    