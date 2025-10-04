from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from ..models import Project, db
from ..parser import parse_message

bp = Blueprint("sales", __name__, url_prefix="/sales")

@bp.route("/upload", methods=["GET", "POST"])
@login_required
def upload_sales():
    if request.method == "POST":
        text = request.form.get("messages")
        parsed = parse_message(text)
        return render_template("sales_preview.html", items=parsed)
    return render_template("sales_upload.html")