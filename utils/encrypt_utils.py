from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

ph = PasswordHasher()

def hash_password(plain_passwd: str) -> str:
    """Genera un hash seguro con salt único y parámetros Argon2id."""
    return ph.hash(plain_passwd)

def verify_passwd(passwd_hash: str, plain_passwd: str) -> bool:
    """Compara la contraseña introducida con el hash guardado."""
    try:
        return ph.verify(passwd_hash, plain_passwd)
    except VerifyMismatchError:
        return False