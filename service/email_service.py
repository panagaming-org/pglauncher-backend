from flask import Blueprint, jsonify, request, url_for, flash, session
from extensions import db
import os
import requests
from datetime import datetime, timezone
import utils.encrypt_utils as encrypt_utils
import utils.email_utils as email_utils
import models.dao.mc_user_dao as mc_user_dao
import models.dao.verify_code_dao as verify_code_dao
import html
import logging
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import utils.html_template_utils as html_template_utils
from flask.cli import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = os.getenv("SMTP_PORT")
SMTP_LOGIN = os.getenv("SMTP_LOGIN")
SMTP_KEY = os.getenv("BREVO_API_KEY")
MAIL_SENDER_EMAIL = os.getenv("MAIL_SENDER_EMAIL")

def send_verification_email(
    to_email: str,
    code: str,
    purpose: str = "verify",
) -> None:
    html_content = html_template_utils.build_verification_email_html(
        code=code,
        purpose=purpose
    )

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = "Creación de nueva Cuenta de TrianaLauncher"
        msg["From"] = MAIL_SENDER_EMAIL
        msg["To"] = to_email

        msg.attach(MIMEText(html_content, "html"))

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_LOGIN, SMTP_KEY)
            server.send_message(msg)
            print("Sent!")
    except Exception as exc:
        db.session.rollback()
        import traceback
        traceback.print_exc()
        raise exc

def verify_email_code(email:str, code:str) -> bool:
    ver_code = verify_code_dao.get_by_email(email)
    if ver_code:
        if ver_code.expires_at > datetime.now(timezone.utc):
            verify_code_dao.delete_code(ver_code.id)
            return False
        
        if not encrypt_utils.verify_passwd(code, ver_code.code_hash):
            verify_code_dao.sum_attempt_code(ver_code)
            return False
        
        return True
    return False

def generate_email_verify_code(email:str) -> bool:
    if verify_code_dao.exist_verify_code_with_email(email, "verify"):
        actual_code = verify_code_dao.get_by_email(email)
        if not code_expired(actual_code):
            verify_code_dao.delete_code(actual_code.id)
        else:
            flash ("info", "Aún tienes un codigo de verificación activado.")
            return False
                
    code_digits = email_utils.generate_six_digit_code()
    hash_code = encrypt_utils.hash_password(code_digits)
    
    verify_code_dao.add_verify_code(
        email=email,
        purpose="verify",
        code_hash=hash_code,
        attempts=0
    )
    
    try:
        send_verification_email(
            to_email=email,
            code=code_digits,
            purpose="verify"
        )
    except Exception as e:
        return False
    
    return True
            
def code_expired(ver_code) -> bool:
    if not ver_code or not ver_code.expires_at:
        return False

    expires_at = ver_code.expires_at
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)

    return True if expires_at > datetime.now(timezone.utc) else False

def verify_code(email:str, purpose:str, code:int) -> bool:
    if not email or not purpose or not code:
        flash("error", "El codigo introducido o no es correcto o no existe.")
        return False
    
    ver_code = verify_code_dao.get_by_email_and_purpose(
        email=email,
        purpose=purpose
    )
    
    if not ver_code:
        flash("error", "El codigo introducido o no es correcto o no existe.")
        return False
    
    if not encrypt_utils.verify_passwd(ver_code.code_hash, str(code)):
        flash("error", "El codigo introducido o no es correcto o no existe.")
        return False
    
    try:
        mc_user_dao.change_user_verified(session["username"])
    except:
        flash("error", "Hubo un fallo a la hora de verificar la cuenta.")
        return False
    
    return True