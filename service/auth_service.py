import os
import models.dao.mc_user_dao as mc_user_dao
from flask import flash
import utils.encrypt_utils as encrypt_utils
import utils.jwt_utils as jwt_utils
from flask.cli import load_dotenv
import models.dao.session_token_dao as session_token_dao
from datetime import datetime, timezone, timedelta

load_dotenv()

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
TTL_JWT = os.getenv("TTL_JWT")

def validate_register(username: str, email:str, passwd:str) -> bool:    
    if not username or not email or not passwd:
        flash("error", "Datos incorrectos o mal introducidos.")
        return False
    
    if mc_user_dao.username_in_use(username):
        flash("error", "El nombre de usuario o correo electronico están en uso.")
        return False
    
    if mc_user_dao.email_in_use(email):
        flash("error", "El nombre de usuario o correo electronico están en uso.")
        return False
    return True

def validate_login(username:str, passwd:str) -> bool:
    mc_user = mc_user_dao.get_user_by_username(username)
    if not mc_user:
        print("Usuario no encontrado")
        return False
    
    if not encrypt_utils.verify_passwd(mc_user.password_hash, passwd):
        print("Error en el Hash")
        return False
    
    if not mc_user.verified:
        print("Usuario no verificado")
        return False
    
    return True

def generate_jwt(username:str):
    user = mc_user_dao.get_user_by_username(username)
    if not user:
        return None, None, None
    
    datetime_now = datetime.now(timezone.utc)
    expires_at = datetime_now + timedelta(hours=12)
    
    try:
        token, jti, expires_at = jwt_utils.create_token(
            user_id=user.id,
            username=username,
            player_uuid=user.uuid,
            ttl_seconds=int(TTL_JWT),
            prefix="pn_",
        )
    except Exception as e:
        print("DEBUG generate_jwt ERROR:", repr(e))
        return None, None, None
   
    try:
        session_token_dao.add_session_token(
            user_id=user.id,
            jti=jti,
            token=token,
            created_at=datetime_now,
            expires_at=expires_at
        )
        return token, jti, expires_at
    except Exception as e:
        raise e

def user_hash_token(username:str) -> bool:
    user = mc_user_dao.get_user_by_username(username)
    return True if session_token_dao.get_by_user_id/(user.id) else False

def token_expired(username:str) -> bool:
    user = mc_user_dao.get_user_by_username(username)
    if not user:
        return False
    
    session_token = session_token_dao.get_token_by_id(user.id)
    if not session_token:
        return False
    
    expires_at = session_token.expires_at
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)
    
    return True if expires_at > datetime.now(timezone.utc) else False

def check_username_and_token(username:str, token:str) -> bool:
    user = mc_user_dao.get_user_by_username(username)
    if not user:
        return False
    
    last_session_token = session_token_dao.get_by_user_id_and_token(
        user_id=user.id, 
        last_token=token
    )
    
    if not last_session_token:
        return False
    
    session_token_dao.delete_token(last_session_token.id)
    return True