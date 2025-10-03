from app import create_app
from models import db, User
from werkzeug.security import generate_password_hash

app = create_app()
with app.app_context():
    u = User(username='admin', password_hash=generate_password_hash('senha123'), contracted_limit_kw=15.0)
    db.session.add(u)
    db.session.commit()
    print("Admin criado")
