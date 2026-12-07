from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.school import School, SchoolStatus
from app.models.user import User, UserRole

from app.schemas.school import SchoolCreate
from app.schemas.user import UserLogin

from app.core.security import hash_password
from app.core.security import (hash_password, verify_password, create_access_token, decode_access_token)


def register_school(db: Session, school_data: SchoolCreate):

    # 1. Hakikisha email ya shule haijatumika
    existing_school = db.query(School).filter(
        School.email == school_data.email
    ).first()

    if existing_school:
        raise ValueError("School email already exists")

    # 2. Hakikisha registration number haijatumika
    existing_registration = db.query(School).filter(
        School.registration_number == school_data.registration_number
    ).first()

    if existing_registration:
        raise ValueError("School registration number already exists")

    # 3. Hakikisha email ya SCHOOL_ADMIN haijatumika
    existing_admin = db.query(User).filter(
        User.email == school_data.admin_email
    ).first()

    if existing_admin:
        raise ValueError("Admin email already exists")

    try:
        # 4. Tengeneza taarifa za shule
        new_school = School(
            name=school_data.name,
            registration_number=school_data.registration_number,
            school_type=school_data.school_type,
            email=school_data.email,
            phone=school_data.phone,
            region=school_data.region,
            district=school_data.district,
            address=school_data.address,
            status=SchoolStatus.PENDING
        )

        db.add(new_school)
        db.flush()

        # 5. Tengeneza SCHOOL_ADMIN
        new_admin = User(
            school_id=new_school.id,
            full_name=school_data.admin_full_name,
            email=school_data.admin_email,
            phone=school_data.admin_phone,
            hashed_password=hash_password(
                school_data.admin_password
            ),
            role=UserRole.SCHOOL_ADMIN,
            is_active=True,
            is_verified=False
        )

        db.add(new_admin)

        # 6. Hifadhi shule na admin pamoja
        db.commit()

        db.refresh(new_school)

        return new_school

    except IntegrityError:
        db.rollback()
        raise ValueError(
            "Registration failed. Some information already exists."
        )

    except Exception:
        db.rollback()
        raise
    
def login_user(db: Session, login_data: UserLogin):

    # 1. Tafuta mtumiaji kwa kutumia email
    user = db.query(User).filter(
        User.email == login_data.email
    ).first()


    if not user:
        raise ValueError("Invalid email or password")


    if not verify_password(
        login_data.password,
        user.hashed_password
    ):
        raise ValueError("Invalid email or password")


    if not user.is_active:
        raise ValueError("Your account is inactive")


    if user.role == UserRole.SUPER_ADMIN:

        if user.school_id is not None:
            raise ValueError("Invalid account configuration")

    else:
        if user.school_id is None:
            raise ValueError("Invalid account configuration")

        school = db.query(School).filter(
            School.id == user.school_id
        ).first()

        if not school or school.status != SchoolStatus.APPROVED:
            raise ValueError(
                "Your school has not been approved yet"
            )

    access_token = create_access_token(
        data={
            "sub": str(user.id),
            "role": user.role.value,
            "school_id": user.school_id
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": user
    }
    
def change_user_password(
    db: Session,
    current_user: User,
    current_password: str,
    new_password: str
):
    # Thibitisha password ya sasa
    if not verify_password(current_password, current_user.hashed_password):
        raise ValueError("Current password is incorrect")

    # Zuia kutumia password ileile
    if current_password == new_password:
        raise ValueError("New password must be different from current password")

    # Tengeneza hash ya password mpya
    current_user.hashed_password = hash_password(new_password)

    # Ruhusu mtumiaji kuendelea kutumia mfumo
    current_user.must_change_password = False

    db.commit()
    db.refresh(current_user)

    return current_user