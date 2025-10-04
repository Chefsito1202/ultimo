from datetime import datetime
from . import db, login_manager
from flask_login import UserMixin

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class UserSession(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    session_token = db.Column(db.String(255), unique=True, nullable=False)
    login_time = db.Column(db.DateTime, default=datetime.utcnow)
    last_active = db.Column(db.DateTime)
    active = db.Column(db.Boolean, default=True)

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    status = db.Column(db.String(20), default="open")
    owner_id = db.Column(db.Integer, db.ForeignKey('user.id'))

# Ejemplo: solo incluyo uno más, pero se deberán agregar los demás modelos
class Stock(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'))
    code = db.Column(db.String(50))
    product_name = db.Column(db.String(255))
    unit_primary = db.Column(db.String(50))
    unit_secondary = db.Column(db.String(50))
    conversion_ratio = db.Column(db.Float)
    stock_initial_qty_primary = db.Column(db.Float)
    stock_initial_value = db.Column(db.Float)
    entradas_qty = db.Column(db.Float, default=0)
    salidas_qty = db.Column(db.Float, default=0)
    stock_current_qty = db.Column(db.Float, default=0)
    price_unit_primary = db.Column(db.Float)