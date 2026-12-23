from extensions import db
from datetime import datetime
from models.entity.SessionToken import SessionToken

def get_token_by_id(id:int) -> SessionToken:
    session_token = db.session.query(SessionToken).filter(SessionToken.id == id).first()
    return session_token

def get_by_user_id(user_id:int) -> SessionToken:
    session_token = db.session.query(SessionToken).filter(SessionToken.user_id == user_id).first()
    return session_token

def get_by_user_id_and_token(user_id:int, last_token:str) -> SessionToken:
    session_token = db.session.query(SessionToken).filter(
        SessionToken.user_id == user_id and SessionToken.token == last_token).first()
    return session_token

def add_session_token(user_id:int, jti:str, token:str, created_at:datetime, revoked_at:datetime = None, expires_at:datetime = None):
    try:
        new_token = SessionToken(
            user_id=user_id,
            jti=jti,
            token=token,
            created_at=created_at,
            revoked_at=revoked_at,
            expires_at=expires_at
        )
        db.session.add(new_token)
        db.session.commit()
    except Exception as e:
        print(e)
        db.session.rollback()
        raise e
    
def delete_token(id:int):
    session_token = get_token_by_id(id)
    try:
        db.session.delete(session_token)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        raise e
