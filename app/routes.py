from flask import Blueprint, render_template, request, redirect, url_for, flash
from .auth import iniciar_sesion

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    return redirect(url_for("main.login_get"))

@bp.route("/login", methods=["GET"])
def login_get():
    correo_prefill = request.args.get("correo", "")
    return render_template("login.html", correo_prefill=correo_prefill)

@bp.route("/login", methods=["POST"])
def login_post():
    correo = request.form.get("correo", "").strip()
    contraseña = request.form.get("contraseña", "").strip()

    if iniciar_sesion(correo, contraseña):
        flash("Ingreso correcto. Bienvenido.", "success")
        return redirect(url_for("main.dashboard", usuario=correo))
    else:
        flash("Usuario o contraseña incorrecta.", "error")
        return redirect(url_for("main.login_get"))

@bp.route("/dashboard")
def dashboard():
    usuario = request.args.get("usuario", "Usuario")
    return render_template("dashboard.html", usuario=usuario)

@bp.route("/saludo")
def saludo():
    nombre = request.args.get("nombre", "invitado")
    return f"Hola, {nombre} — esto demuestra uso de GET."
