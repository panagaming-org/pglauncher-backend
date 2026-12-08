import models.dao.mc_user_dao as mc_user_dao
from flask import flash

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