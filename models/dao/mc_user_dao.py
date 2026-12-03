from extensions import db
from models.entity.McUser import McUser

class McUserDAO:

    @staticmethod
    def get_user_by_username(username) -> McUser:
        user = db.session.query(McUser).filter(McUser.username == username).first()
        return user

    @staticmethod
    def get_user_by_email(email) -> McUser:
        user = db.session.query(McUser).filter(McUser.email == email).first()
        return user