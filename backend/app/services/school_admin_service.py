import secrets

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.user import User, UserRole
from app.schemas.user import SchoolUserCreate, SchoolUserUpdate, UserStatusUpdate

from app.core.security import hash_password
from app.models.parent_student import ParentStudent


def create_school_user(
    db: Session,
    user_data: SchoolUserCreate,
    school_id: int
):
    # 1. Hakikisha email haijatumika
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise ValueError("Email already exists")

    # 2. Tengeneza password ya muda
    temporary_password = secrets.token_urlsafe(12)

    try:
        # 3. Tengeneza akaunti mpya
        new_user = User(
            school_id=school_id,
            full_name=user_data.full_name,
            email=user_data.email,
            phone=user_data.phone,
            hashed_password=hash_password(temporary_password),
            role=UserRole(user_data.role.value),
            is_active=True,
            is_verified=False,
            must_change_password=True
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        # 4. Rudisha taarifa pamoja na password ya muda
        return {
            "user": new_user,
            "temporary_password": temporary_password
        }

    except IntegrityError:
        db.rollback()
        raise ValueError(
            "User registration failed. Email may already exist."
        )

    except Exception:
        db.rollback()
        raise
    
def get_school_users(
    db: Session,
    school_id: int
):
    users = db.query(User).filter(
        User.school_id == school_id
    ).order_by(User.id.asc()).all()

    return users

def get_school_user_by_id(
    db: Session,
    user_id: int,
    school_id: int
):
    user = db.query(User).filter(
        User.id == user_id,
        User.school_id == school_id
    ).first()

    return user

def update_school_user(
    db: Session,
    user_id: int,
    school_id: int,
    user_data: SchoolUserUpdate
):
    # Tafuta mtumiaji ndani ya shule husika
    user = db.query(User).filter(
        User.id == user_id,
        User.school_id == school_id
    ).first()

    if not user:
        raise ValueError("User not found in your school")

    # Pata taarifa zilizotumwa tu
    update_data = user_data.model_dump(exclude_unset=True)

    # Hakikisha jina na email havijawekwa kuwa null
    if "full_name" in update_data and update_data["full_name"] is None:
        raise ValueError("Full name cannot be empty")

    if "email" in update_data and update_data["email"] is None:
        raise ValueError("Email cannot be empty")

    # Hakikisha email haijatumika na mtumiaji mwingine
    if "email" in update_data:
        existing_user = db.query(User).filter(
            User.email == update_data["email"],
            User.id != user_id
        ).first()

        if existing_user:
            raise ValueError("Email already exists")

    try:
        # Sasisha taarifa zilizotumwa
        for field, value in update_data.items():
            setattr(user, field, value)

        db.commit()
        db.refresh(user)

        return user

    except IntegrityError:
        db.rollback()
        raise ValueError("Update failed. Email may already exist.")

    except Exception:
        db.rollback()
        raise
    
def deactivate_school_user(
    db: Session,
    user_id: int,
    school_id: int,
    requester_user_id: int
):
    # Tafuta mtumiaji ndani ya shule husika
    user = db.query(User).filter(
        User.id == user_id,
        User.school_id == school_id
    ).first()

    if not user:
        raise ValueError("User not found in your school")

    # Zuia SCHOOL_ADMIN kujifuta mwenyewe
    if user.id == requester_user_id:
        raise ValueError("You cannot deactivate your own account")

    # Zuia kufuta akaunti ya SCHOOL_ADMIN
    if user.role == UserRole.SCHOOL_ADMIN:
        raise ValueError("School Admin account cannot be deactivated here")

    # Hakikisha akaunti haijazimwa tayari
    if not user.is_active:
        raise ValueError("User account is already inactive")

    try:
        # Soft Delete
        user.is_active = False

        db.commit()
        db.refresh(user)

        return user

    except Exception:
        db.rollback()
        raise
    
def update_school_user_status(
    db: Session,
    user_id: int,
    school_id: int,
    requester_user_id: int,
    status_data: UserStatusUpdate
):
    user = db.query(User).filter(
        User.id == user_id,
        User.school_id == school_id
    ).first()

    if not user:
        raise ValueError("User not found in your school")

    if user.id == requester_user_id:
        raise ValueError("You cannot change your own account status")

    if user.role == UserRole.SCHOOL_ADMIN:
        raise ValueError("School Admin account status cannot be changed here")

    if user.is_active == status_data.is_active:
        current_status = "active" if user.is_active else "inactive"
        raise ValueError(f"User account is already {current_status}")

    try:
        user.is_active = status_data.is_active

        db.commit()
        db.refresh(user)

        return user

    except Exception:
        db.rollback()
        raise
    
def reset_school_user_password(
    db: Session,
    user_id: int,
    school_id: int,
    requester_user_id: int
):
    # Tafuta mtumiaji ndani ya shule husika
    user = db.query(User).filter(
        User.id == user_id,
        User.school_id == school_id
    ).first()

    if not user:
        raise ValueError("User not found in your school")

    # Zuia School Admin kujibadilishia password kupitia endpoint hii
    if user.id == requester_user_id:
        raise ValueError("You cannot reset your own password here")

    # Zuia kubadilisha password ya SCHOOL_ADMIN mwingine
    if user.role == UserRole.SCHOOL_ADMIN:
        raise ValueError("School Admin password cannot be reset here")

    try:
        # Tengeneza temporary password mpya
        temporary_password = secrets.token_urlsafe(12)

        # Hifadhi password iliyohashishwa
        user.hashed_password = hash_password(temporary_password)

        # Lazimisha mtumiaji kubadilisha password baada ya login
        user.must_change_password = True

        db.commit()
        db.refresh(user)

        return {
            "user": user,
            "temporary_password": temporary_password
        }

    except Exception:
        db.rollback()
        raise
    
# PARENT - STUDENT RELATIONSHIP SERVICES

# Kuunganisha mzazi na mwanafunzi
def link_parent_to_student(
    db: Session,
    school_id: int,
    parent_id: int,
    student_id: int
):
    # Hakikisha mzazi yupo kwenye shule husika
    parent = db.query(User).filter(
        User.id == parent_id,
        User.school_id == school_id,
        User.role == UserRole.PARENT,
        User.is_active == True
    ).first()

    if not parent:
        raise ValueError("Parent not found or inactive in this school")

    # Hakikisha mwanafunzi yupo kwenye shule husika
    student = db.query(User).filter(
        User.id == student_id,
        User.school_id == school_id,
        User.role == UserRole.STUDENT,
        User.is_active == True
    ).first()

    if not student:
        raise ValueError("Student not found or inactive in this school")

    # Hakikisha uhusiano huu haupo tayari
    existing_relationship = db.query(ParentStudent).filter(
        ParentStudent.school_id == school_id,
        ParentStudent.parent_id == parent_id,
        ParentStudent.student_id == student_id
    ).first()

    if existing_relationship:
        raise ValueError("This parent is already linked to this student")

    # Tengeneza uhusiano
    relationship = ParentStudent(
        school_id=school_id,
        parent_id=parent_id,
        student_id=student_id
    )

    try:
        db.add(relationship)
        db.commit()
        db.refresh(relationship)

        return relationship

    except Exception:
        db.rollback()
        raise


# Kupata watoto wote wa mzazi
def get_parent_students(
    db: Session,
    school_id: int,
    parent_id: int
):
    parent = db.query(User).filter(
        User.id == parent_id,
        User.school_id == school_id,
        User.role == UserRole.PARENT
    ).first()

    if not parent:
        raise ValueError("Parent not found in this school")

    relationships = db.query(ParentStudent).filter(
        ParentStudent.school_id == school_id,
        ParentStudent.parent_id == parent_id
    ).all()

    student_ids = [relationship.student_id for relationship in relationships]

    if not student_ids:
        return []

    return db.query(User).filter(
        User.id.in_(student_ids),
        User.school_id == school_id,
        User.role == UserRole.STUDENT
    ).all()


# Kupata wazazi wote wa mwanafunzi
def get_student_parents(
    db: Session,
    school_id: int,
    student_id: int
):
    student = db.query(User).filter(
        User.id == student_id,
        User.school_id == school_id,
        User.role == UserRole.STUDENT
    ).first()

    if not student:
        raise ValueError("Student not found in this school")

    relationships = db.query(ParentStudent).filter(
        ParentStudent.school_id == school_id,
        ParentStudent.student_id == student_id
    ).all()

    parent_ids = [relationship.parent_id for relationship in relationships]

    if not parent_ids:
        return []

    return db.query(User).filter(
        User.id.in_(parent_ids),
        User.school_id == school_id,
        User.role == UserRole.PARENT
    ).all()


# Kuondoa uhusiano kati ya mzazi na mwanafunzi
def unlink_parent_student(
    db: Session,
    school_id: int,
    parent_id: int,
    student_id: int
):
    relationship = db.query(ParentStudent).filter(
        ParentStudent.school_id == school_id,
        ParentStudent.parent_id == parent_id,
        ParentStudent.student_id == student_id
    ).first()

    if not relationship:
        raise ValueError("Parent-student relationship not found")

    try:
        db.delete(relationship)
        db.commit()

        return True

    except Exception:
        db.rollback()
        raise
    
