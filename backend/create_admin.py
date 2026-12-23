
import os
from dotenv import load_dotenv

load_dotenv()

from app.database import SessionLocal
from app.models import Admin
from app.security import hash_password


def create_admin():
    username = os.getenv("ADMIN_USERNAME")
    password = os.getenv("ADMIN_PASSWORD")

    if not username or not password:
        raise RuntimeError(
            "ADMIN_USERNAME or ADMIN_PASSWORD is missing in .env"
        )

    if len(password) < 12:
        raise RuntimeError(
            "Admin password must contain at least 12 characters."
        )

    db = SessionLocal()

    try:
        existing_admin = db.query(Admin).filter(
            Admin.username == username
        ).first()

        if existing_admin:
            print("Admin account already exists.")
            return

        admin = Admin(
            username=username,
            hashed_password=hash_password(password),
            is_active=True
        )

        db.add(admin)
        db.commit()

        print("Admin account created successfully!")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()
