from extensions import db
from datetime import datetime, timezone
from models.entity.VerificationCode import VerificationCode

def get_by_email(email:str) -> VerificationCode:
    ver_code = db.session.query(VerificationCode).filter(VerificationCode.email == email).first()
    return ver_code

def add_verify_code(email:str, purpose:str, code_hash:str, attempts:int = 0):
    try:
        new_code = VerificationCode(
            email=email,
            purpose=purpose,
            code_hash=code_hash,
            attempts=attempts
        )
        db.session.add(new_code)
        db.session.commit()
    except Exception as exc:
        db.session.rollback()
        import traceback
        traceback.print_exc()
    
def get_by_id(id:int) -> VerificationCode:
    ver_code = db.session.query(VerificationCode).filter(VerificationCode.id == id).first()
    return ver_code

def get_by_email_and_purpose(email:str, purpose:str) -> VerificationCode:
    ver_code = db.session.query(VerificationCode).filter(
        VerificationCode.email == email and VerificationCode.purpose == purpose
    ).first()
    return ver_code
    
def delete_code(id:int):
    ver_code = get_by_id(id)
    db.session.delete(ver_code)
    db.session.commit()

def sum_attempt_code(ver_code:VerificationCode):
    ver_code.attempts += 1
    db.session.commit()

def exist_verify_code_with_email(email:str, purpose:str) -> bool:
    ver_code = db.session.query(VerificationCode).filter(
        VerificationCode.email == email and VerificationCode.purpose == purpose
    ).first()
    print(ver_code)
    return True if ver_code else False