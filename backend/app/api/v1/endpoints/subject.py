
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User, UserRole
from app.core.dependencies import get_current_user

from app.schemas.subject import (
    SubjectCreate,
    SubjectUpdate,
    SubjectResponse,
)

from app.services.results_service import (
    create_subject,
    get_subjects,
    get_subject_by_id,
    update_subject,
)


router = APIRouter(
    prefix="/subjects",
    tags=["Subjects"]
)


# =====================================================
# HELPER: SCHOOL ADMIN AUTHORIZATION
# =====================================================

def verify_school_admin(current_user: User):

    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can manage subjects."
        )

    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not linked to a school."
        )


# =====================================================
# 1. CREATE SUBJECT
# =====================================================

@router.post(
    "",
    response_model=SubjectResponse,
    status_code=status.HTTP_201_CREATED
)
def create_subject_endpoint(
    subject_data: SubjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return create_subject(
            db=db,
            school_id=current_user.school_id,
            subject_data=subject_data
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


# =====================================================
# 2. GET ALL SUBJECTS
# =====================================================

@router.get(
    "",
    response_model=list[SubjectResponse]
)
def get_subjects_endpoint(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    return get_subjects(
        db=db,
        school_id=current_user.school_id
    )


# =====================================================
# 3. GET SUBJECT BY ID
# =====================================================

@router.get(
    "/{subject_id}",
    response_model=SubjectResponse
)
def get_subject_by_id_endpoint(
    subject_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return get_subject_by_id(
            db=db,
            subject_id=subject_id,
            school_id=current_user.school_id
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


# =====================================================
# 4. UPDATE SUBJECT
# =====================================================

@router.put(
    "/{subject_id}",
    response_model=SubjectResponse
)
def update_subject_endpoint(
    subject_id: int,
    subject_data: SubjectUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return update_subject(
            db=db,
            subject_id=subject_id,
            school_id=current_user.school_id,
            subject_data=subject_data
        )

    except ValueError as error:
        error_message = str(error)

        if error_message == "Subject not found.":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_message
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )