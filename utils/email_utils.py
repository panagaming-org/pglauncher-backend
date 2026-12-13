from flask import current_app
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer
from datetime import datetime, timedelta, timezone
import hashlib
import secrets

def _get_serializer() -> URLSafeTimedSerializer:
    return URLSafeTimedSerializer(
        secret_key=current_app.config["SECRET_KEY"],
        salt="panagaming-email-verify",
    )

def generate_email_verification_token(user_id: int, email: str) -> str:
    serializer = _get_serializer()
    return serializer.dumps({"user_id": user_id, "email": email})

def verify_email_token(token: str, max_age_seconds: int = 86400) -> dict | None:
    serializer = _get_serializer()
    try:
        data = serializer.loads(token, max_age=max_age_seconds)
        return data
    except (SignatureExpired, BadSignature):
        return None

def generate_six_digit_code() -> str:
    return f"{secrets.randbelow(1_000_000):06d}"

def hash_security_code(code: str) -> str:
    return hashlib.sha256(code.strip().encode("utf-8")).hexdigest()
