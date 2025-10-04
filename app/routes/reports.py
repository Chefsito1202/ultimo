from flask import Blueprint, render_template
from flask_login import login_required

bp = Blueprint("reports", __name__, url_prefix="/reports")

@bp.route("/")
@login_required
def view_reports():
    return render_template("reports_dashboard.html")