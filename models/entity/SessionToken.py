from datetime import datetime
from extensions import db

class SessionToken(db.Model):
    __tablename__ = 'session_tokens'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('mc_users.id'), nullable=False, unique=True)
    jti = db.Column(db.String(1000), unique=True, nullable=True)
    token = db.Column(db.String(1000), unique=True, nullable=False, index=True)
    created_at = db.Column(db.DateTime(timezone=True), default=datetime.utcnow)
    revoked_at = db.Column(db.DateTime(timezone=True), nullable=True)
    expires_at = db.Column(db.DateTime(timezone=True), nullable=True)

    
    user = db.relationship("McUser", back_populates="sessions")

    @property
    def is_active(self) -> bool:
        return self.revoked_at is None and (self.expires_at is None or self.expires_at > datetime.utcnow())

