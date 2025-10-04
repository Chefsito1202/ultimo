from flask import Blueprint, render_template
from flask_login import login_required
from ..models import Template

bp = Blueprint("templates", __name__, url_prefix="/templates")

@bp.route("/")
@login_required
def list_templates():
    templates = Template.query.all()
    return render_template("templates_list.html", templates=templates)