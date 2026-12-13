from extensions import db
from models.entity.McUser import McUser


def get_user_by_username(username) -> McUser:
    user = db.session.query(McUser).filter(McUser.username == username).first()
    return user

def get_user_by_email(email) -> McUser:
    user = db.session.query(McUser).filter(McUser.email == email).first()
    return user

def username_in_use(username:str) -> bool:
    return True if get_user_by_username(username) else False

def change_user_verified(username:str):
    user = get_user_by_username(username)
    try:
        user.verified = True
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        raise e

def email_in_use(email:str) -> bool:
    return True if get_user_by_email(email) else False

def add_user(uuid:str, username:str, email:str, passwd_hash:str):
    try:
        new_user = McUser(
            uuid=uuid,
            username=username,
            email=email,
            password_hash=passwd_hash
        )
        db.session.add(new_user)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        raise e
