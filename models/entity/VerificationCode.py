from datetime import datetime, timezone, timedelta
from extensions import db

def utc_now():
    return datetime.now(timezone.utc)

def utc_expires():
    return datetime.now(timezone.utc) + timedelta(minutes=10)

class VerificationCode(db.Model):
    __tablename__ = "verification_codes"
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email = db.Column(db.String(120), nullable=False, unique=True, index=True)
    purpose = db.Column(db.String(32), nullable=False, index=True)
    code_hash = db.Column(db.String(1000), nullable=False)
    attempts = db.Column(db.Integer, nullable=False, default=0)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=utc_now)
    expires_at = db.Column(db.DateTime(timezone=True), nullable=False, default=utc_expires)
    used_at = db.Column(db.DateTime(timezone=True), nullable=True)