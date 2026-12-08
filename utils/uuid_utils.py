import uuid

def generate_uuid() -> str:
    """Genera un UUID v4 aleatorio en formato estándar (con guiones)."""
    return str(uuid.uuid4())

def generate_user_uuid(username:str) -> str:
    """Genera siempre el mismo UUID v5 para un mismo nombre de usuario."""
    namespace = uuid.NAMESPACE_DNS
    return str(uuid.uuid5(namespace, f"pg:{username.strip().lower()}"))