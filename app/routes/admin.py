from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import User, UserSession, db

bp = Blueprint("admin", __name__, url_prefix="/admin")

@bp.before_request
def check_admin():
    if not current_user.is_authenticated or not current_user.is_admin:
        flash("Acceso restringido.", "danger")
        return redirect(url_for("auth.login"))

@bp.route("/sessions")
@login_required
def sessions():
    sessions_list = UserSession.query.all()
    return render_template("admin_sessions.html", sessions=sessions_list)

@bp.route("/sessions/<int:session_id>/logout")
@login_required
def force_logout(session_id):
    session_entry = UserSession.query.get_or_404(session_id)
    session_entry.active = False
    db.session.commit()
    flash(f"Sesión {session_id} forzada a logout.", "info")
    return redirect(url_for("admin.sessions"))