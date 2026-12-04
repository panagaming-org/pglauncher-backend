from flask import Blueprint, render_template, url_for, redirect, request, flash

auth_view = Blueprint("auth_view", __name__)

@auth_view.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("auth/login.jinja")


@auth_view.route("/register", methods= ["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("auth/register.jinja")