from flask import Blueprint, render_template, url_for, redirect, request, flash
import service.auth_servide as auth_service
import service.mc_user_service as mc_user_service

auth_view = Blueprint("auth_view", __name__)

@auth_view.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("auth/login.jinja")


@auth_view.route("/register", methods= ["GET", "POST"])
def register():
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
        return redirect(url_for('auth.register'))
    
    mc_user_service.register_user(
        username=username,
        email=email,
        passwd=passwd
    )
    
    return redirect(url_for('auth.verify_email'))
        

@auth_view.route("/verify-email", methods=["GET", "POST"])
def verify_email():
    if request.method == "GET":
        return render_template("auth/email_validation.jinja")
    