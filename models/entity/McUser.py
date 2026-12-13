from datetime import datetime, timezone
import uuid
from extensions import db

class McUser(db.Model):
    __tablename__ = 'mc_users'

    id = db.Column(db.Integer, primary_key=True)
    uuid = db.Column(db.String(36), unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
    username = db.Column(db.String(255), unique=True, nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), default=datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime(timezone=True), default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))
    verified = db.Column(db.Boolean, default=False)
    is_banned = db.Column(db.Boolean, default=False)
    
    sessions = db.relationship("SessionToken", back_populates="user", cascade="all, delete-orphan")

    def __repr__(self):
        return f'<McUser {self.username}>'

