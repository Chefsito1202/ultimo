from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user
from werkzeug.security import check_password_hash
from ..models import User, UserSession, db
from ..forms import LoginForm, RegisterForm
import uuid
from datetime import datetime

bp = Blueprint("auth", __name__, url_prefix="/auth")

@bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("projects.list_projects"))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and check_password_hash(user.password_hash, form.password.data):
            login_user(user)
            token = str(uuid.uuid4())
            session_entry = UserSession(user_id=user.id, session_token=token, login_time=datetime.utcnow(), active=True)
            db.session.add(session_entry)
            db.session.commit()
            flash("Has iniciado sesión correctamente.", "success")
            return redirect(url_for("projects.list_projects"))
        else:
            flash("Credenciales incorrectas.", "danger")
    return render_template("login.html", form=form)

@bp.route("/logout")
def logout():
    if current_user.is_authenticated:
        UserSession.query.filter_by(user_id=current_user.id, active=True).update({"active": False})
        db.session.commit()
        logout_user()
        flash("Sesión cerrada.", "info")
    return redirect(url_for("auth.login"))

@bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        existing = User.query.filter_by(email=form.email.data).first()
        if existing:
            flash("El email ya está registrado.", "warning")
        else:
            from ..utils import hash_password
            user = User(email=form.email.data, password_hash=hash_password(form.password.data))
            db.session.add(user)
            db.session.commit()
            flash("Registro exitoso. Ahora puedes iniciar sesión.", "success")
            return redirect(url_for("auth.login"))
    return render_template("register.html", form=form)