import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf import CSRFProtect
from dotenv import load_dotenv

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()

def create_app():
    load_dotenv()
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'changeme')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///data.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    from .routes import auth, admin, projects, sales, purchases, stock, expenses, templates, reports
    app.register_blueprint(auth.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(projects.bp)
    app.register_blueprint(sales.bp)
    app.register_blueprint(purchases.bp)
    app.register_blueprint(stock.bp)
    app.register_blueprint(expenses.bp)
    app.register_blueprint(templates.bp)
    app.register_blueprint(reports.bp)

    @app.cli.command("init-db")
    def init_db():
        db.create_all()
        from .models import User
        from werkzeug.security import generate_password_hash
        admin_email = os.getenv("ADMIN_EMAIL")
        admin_pw = os.getenv("ADMIN_PW")
        if admin_email and admin_pw:
            if not User.query.filter_by(email=admin_email).first():
                user = User(email=admin_email,
                            password_hash=generate_password_hash(admin_pw),
                            is_admin=True)
                db.session.add(user)
                db.session.commit()
                print(f"Admin creado: {admin_email}")
        print("Base de datos inicializada.")

    return app

app = create_app()