import sys
from pathlib import Path
from getpass import getpass

# Ruhusu Python kuitambua package ya app
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.db.database import SessionLocal
from app.models.user import User, UserRole
from app.core.security import hash_password


def create_super_admin():

    db = SessionLocal()

    try:
        print("\n===== CREATE SUPER ADMIN =====\n")

        # Pata taarifa za Super Admin
        full_name = input("Enter full name: ").strip()
        email = input("Enter email: ").strip().lower()

        password = getpass("Enter password: ")
        confirm_password = getpass("Confirm password: ")

        # Hakiki taarifa
        if not full_name or not email:
            print("Error: Name and email are required.")
            return

        if len(password) < 8:
            print("Error: Password must contain at least 8 characters.")
            return

        if password != confirm_password:
            print("Error: Passwords do not match.")
            return

        # Hakikisha email haijatumika
        existing_user = db.query(User).filter(
            User.email == email
        ).first()

        if existing_user:
            print("Error: This email is already registered.")
            return

        # Tengeneza Super Admin
        super_admin = User(
            school_id=None,
            full_name=full_name,
            email=email,
            hashed_password=hash_password(password),
            role=UserRole.SUPER_ADMIN,
            is_active=True,
            is_verified=True
        )

        db.add(super_admin)
        db.commit()
        db.refresh(super_admin)

        print("\nSUPER ADMIN CREATED SUCCESSFULLY!")
        print(f"User ID: {super_admin.id}")
        print(f"Name: {super_admin.full_name}")
        print(f"Email: {super_admin.email}")
        print(f"Role: {super_admin.role.value}")

    except Exception as error:
        db.rollback()
        print(f"\nError creating Super Admin: {error}")

    finally:
        db.close()


if __name__ == "__main__":
    create_super_admin()