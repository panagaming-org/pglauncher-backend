from flask import Blueprint, render_template, url_for, session ,redirect, request, flash
import service.auth_service as auth_service
import service.mc_user_service as mc_user_service
import service.email_service as email_service

auth_view = Blueprint("auth_view", __name__)

@auth_view.route("/register", methods=["GET", "POST"])
def register():
    if 'email' in session:
        return redirect(url_for('auth_view.verify_email'))
    
    if request.method == "GET":
        return render_template("auth/register.jinja")

    username = request.form.get("username")
    email = request.form.get("email")
    passwd = request.form.get("password")
    passwd_confirm = request.form.get("confirm_password")
        
    if passwd != passwd_confirm:
        flash("error", "Las contraseñas no son exactas.")
        return redirect(url_for('auth.register'))

    if not auth_service.validate_register(username, email, passwd):
        flash("error", "Hay datos incorrectos o el usuario y el correo ya está en uso.")
        return redirect(url_for('auth_view.register'))
    
    if email_service.generate_email_verify_code(email):
        session['username'] = username
        session['email'] = email
        
        try:
            mc_user_service.register_user(
                username=username,
                email=email,
                passwd=passwd
            )
        except Exception as e:
            import traceback
            traceback.print_exc()
                
        return redirect(url_for('auth_view.verify_email'))
    return redirect(url_for('auth_view.register'))

@auth_view.route("/verify-email", methods=["GET", "POST"])
def verify_email():
    if not 'username' in session:
        return redirect(url_for('auth_view.register'))
    
    if request.method == "GET":
        return render_template("auth/email_validation.jinja")
    
    verify_code = int(request.form.get("code"))
    if not verify_code:
        flash("warning", "Tienes que introducir el codigo de verificación.")
        return redirect(url_for('auth_view.verify_email'))
    
    if email_service.verify_code(session["email"], "verify", verify_code):
        return redirect(url_for('auth_view.confirm_register_verify'))

@auth_view.route("/confirm-register-verify", methods=["GET"])
def confirm_register_verify():
    if 'username' in session:
        aux_email = session['email']
        aux_username = session['username']
        
        session.clear()
        
        return render_template(
            "auth/confirmed_registration.jinja",
            email=aux_email,
            username=aux_username
        )

    return redirect(url_for('auth_view.register'))