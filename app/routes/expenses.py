from flask import Blueprint, render_template
from flask_login import login_required
from ..models import Expense

bp = Blueprint("expenses", __name__, url_prefix="/expenses")

@bp.route("/")
@login_required
def list_expenses():
    expenses = Expense.query.all()
    return render_template("expenses_list.html", expenses=expenses)