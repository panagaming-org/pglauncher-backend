import os
from datetime import datetime, timedelta, timezone
import uuid
import jwt
from flask.cli import load_dotenv

load_dotenv()

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
JWT_ALGORITHM = "HS256"

def create_token(
        user_id: int,
        username: str,
        player_uuid: str,
        ttl_seconds: int,
        prefix: str = "pn_"
):
    """
    Create a JWT token for a user.

    :param user_id: The ID of the user.
    :param username: The username of the user.
    :param player_uuid: The UUID of the player.
    :param ttl_seconds: Time to live in seconds.
    :param prefix: Prefix for the token (e.g., "Bearer").
    :return: A JWT token as a string.
    """
    
    ttl_seconds = int(ttl_seconds)
    now = datetime.now(timezone.utc)
    expires_at = now + timedelta(seconds=ttl_seconds)
    jti = str(uuid.uuid4())

    payload = {
        "sub": str(user_id),
        "username": username,
        "uuid": player_uuid,
        "jti": jti,
        "iss": "panagaming-backend",
        "aud": "panagaming-launcher",
        "iat": int(now.timestamp()),
        "exp": int(expires_at.timestamp()),
    }

    encoded = jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)
    result = (f"{prefix}{encoded}", jti, expires_at)
    print("DEBUG create_token:", result)
    return result

def decode_token(raw_token: str, prefix: str) -> dict:
    if not raw_token or not raw_token.startswith("pn_"):
        raise ValueError("Formato de Token inválido.")

    jwt_part = raw_token.removeprefix(prefix)
    
    return jwt.decode(
        jwt_part,
        JWT_SECRET_KEY,
        algorithms=[JWT_ALGORITHM],
        issuer="panagaming-backend",
        audience="panagaming-launcher"
    )