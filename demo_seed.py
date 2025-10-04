from app import create_app, db
from app.models import User, Stock, Project
from werkzeug.security import generate_password_hash
from datetime import date

app = create_app()
with app.app_context():
    # Crear usuario admin de demo
    if not User.query.filter_by(email="admin@demo.com").first():
        admin = User(email="admin@demo.com",
                     password_hash=generate_password_hash("admin123"),
                     is_admin=True)
        db.session.add(admin)

    # Proyecto demo
    proj = Project(name="Enero 2025", start_date=date(2025, 1, 1), owner_id=1)
    db.session.add(proj)

    # Producto demo en stock
    stock_item = Stock(
        project_id=1,
        code="P001",
        product_name="Vaso blanco 15",
        unit_primary="caja",
        unit_secondary="unidad",
        conversion_ratio=1000,
        stock_initial_qty_primary=10,
        stock_initial_value=2000,
        stock_current_qty=10,
        price_unit_primary=200
    )
    db.session.add(stock_item)

    db.session.commit()
    print("Datos demo insertados ✅")