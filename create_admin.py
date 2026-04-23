"""Create the default admin user. Run once after db.create_all()."""
from app import app
from models import db, Admin
from utils import hash_password

with app.app_context():
    if Admin.query.filter_by(email="admin@portal.com").first():
        print("Admin already exists.")
    else:
        admin = Admin(
            name="Placement Admin",
            email="admin@portal.com",
            password_hash=hash_password("admin123"),
        )
        db.session.add(admin)
        db.session.commit()
        print("Admin created: email=admin@portal.com, password=admin123")
