from flask import Blueprint, render_template
from flask_login import login_required
from ..models import Stock

bp = Blueprint("stock", __name__, url_prefix="/stock")

@bp.route("/")
@login_required
def view_stock():
    stock_items = Stock.query.all()
    return render_template("stock_list.html", stock=stock_items)