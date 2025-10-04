from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import Project, db
from datetime import datetime

bp = Blueprint("projects", __name__, url_prefix="/projects")

@bp.route("/")
@login_required
def list_projects():
    projects = Project.query.all()
    return render_template("projects_list.html", projects=projects)

@bp.route("/create", methods=["GET", "POST"])
@login_required
def create_project():
    if request.method == "POST":
        name = request.form.get("name")
        start_date = datetime.strptime(request.form.get("start_date"), "%Y-%m-%d")
        proj = Project(name=name, start_date=start_date, owner_id=current_user.id)
        db.session.add(proj)
        db.session.commit()
        flash("Proyecto creado.", "success")
        return redirect(url_for("projects.list_projects"))
    return render_template("project_form.html")