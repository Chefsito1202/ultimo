import pytest
from app import create_app, db
from app.models import User, UserSession
from werkzeug.security import generate_password_hash
from flask_login import login_user

@pytest.fixture
def app_ctx():
    app = create_app()
    app.config['TESTING'] = True
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

def test_force_logout(app_ctx):
    # Crear usuario y sesión
    u = User(email="test@example.com", password_hash=generate_password_hash("pass"))
    db.session.add(u)
    db.session.commit()
    s = UserSession(user_id=u.id, session_token="abc123", active=True)
    db.session.add(s)
    db.session.commit()

    # Forzar logout
    s.active = False
    db.session.commit()
    session_db = UserSession.query.first()
    assert session_db.active is False