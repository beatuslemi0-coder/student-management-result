from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.dependencies import get_authenticated_user
from app.models.user import User, UserRole

from app.schemas.student_enrollment import (
    StudentEnrollmentCreate,
    StudentEnrollmentUpdate,
    StudentEnrollmentResponse
)

from app.services.results_service import (
    create_student_enrollment,
    get_student_enrollments,
    get_student_enrollment_by_id,
    update_student_enrollment
)


router = APIRouter(
    prefix="/student-enrollments",
    tags=["Student Enrollments"]
)


# Hakikisha mtumiaji ni SCHOOL_ADMIN
def get_school_admin(
    current_user: User = Depends(get_authenticated_user)
):
    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only School Admin can manage student enrollments."
        )

    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="School Admin is not assigned to any school."
        )

    return current_user

# ==========================================
# CREATE STUDENT ENROLLMENT
# ==========================================

@router.post(
    "/",
    response_model=StudentEnrollmentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_enrollment(
    enrollment_data: StudentEnrollmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_school_admin)
):
    try:
        enrollment = create_student_enrollment(
            db=db,
            school_id=current_user.school_id,
            enrollment_data=enrollment_data
        )

        return enrollment

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
        
# ==========================================
# GET ALL STUDENT ENROLLMENTS
# ==========================================

@router.get(
    "/",
    response_model=list[StudentEnrollmentResponse]
)
def read_student_enrollments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_school_admin)
):
    try:
        enrollments = get_student_enrollments(
            db=db,
            school_id=current_user.school_id
        )

        return enrollments

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
        
# ==========================================
# GET STUDENT ENROLLMENT BY ID
# ==========================================

@router.get(
    "/{enrollment_id}",
    response_model=StudentEnrollmentResponse
)
def read_student_enrollment(
    enrollment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_school_admin)
):
    try:
        enrollment = get_student_enrollment_by_id(
            db=db,
            enrollment_id=enrollment_id,
            school_id=current_user.school_id
        )

        return enrollment

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
        
# ==========================================
# UPDATE STUDENT ENROLLMENT
# ==========================================

@router.put(
    "/{enrollment_id}",
    response_model=StudentEnrollmentResponse
)
def update_enrollment(
    enrollment_id: int,
    enrollment_data: StudentEnrollmentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_school_admin)
):
    try:
        enrollment = update_student_enrollment(
            db=db,
            enrollment_id=enrollment_id,
            school_id=current_user.school_id,
            enrollment_data=enrollment_data
        )

        return enrollment

    except ValueError as e:
        error_message = str(e)

        if error_message == "Student enrollment not found.":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_message
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )