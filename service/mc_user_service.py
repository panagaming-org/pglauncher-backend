import models.dao.mc_user_dao as mc_user_dao
import utils.uuid_utils as uuid_utils
import utils.encrypt_utils as encrypt_utils
from flask import flash

def register_user(username:str, email:str, passwd:str):
    user_uuid = uuid_utils.generate_uuid()
    hash_passwd = encrypt_utils.hash_password(passwd)
    
    try:
        mc_user_dao.add_user(
            uuid=user_uuid,
            username=username,
            email=email,
            passwd_hash=hash_passwd
        )
    except Exception as e:
        flash("error", "Hubo un fallo a la hora de registrar un usuario.")
        print(e)

def user_registered(username:str) -> bool:
    user = mc_user_dao.get_user_by_username(username)
    return True if user and user.verified else False