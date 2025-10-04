from flask import Blueprint, render_template, request
from flask_login import login_required
from ..parser import parse_message

bp = Blueprint("purchases", __name__, url_prefix="/purchases")

@bp.route("/upload", methods=["GET", "POST"])
@login_required
def upload_purchases():
    if request.method == "POST":
        text = request.form.get("messages")
        parsed = parse_message(text)
        return render_template("purchases_preview.html", items=parsed)
    return render_template("purchases_upload.html")