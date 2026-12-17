from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User, UserRole
from app.schemas.user import UserResponse
from app.core.dependencies import get_current_user

from app.services.school_admin_service import get_parent_students
from app.models.parent_student import ParentStudent


router = APIRouter(
    prefix="/parent",
    tags=["Parent Dashboard"]
)


# Parent anaweza kuona watoto wake pekee
@router.get(
    "/my-children",
    response_model=list[UserResponse]
)
def get_my_children(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Hakikisha mtumiaji ni mzazi
    if current_user.role != UserRole.PARENT:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only parents can access this resource"
        )

    # Hakikisha mzazi anahusishwa na shule
    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Parent is not assigned to a school"
        )

    try:
        students = get_parent_students(
            db=db,
            school_id=current_user.school_id,
            parent_id=current_user.id
        )

        return students

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )
        
# Kupata taarifa za mtoto mmoja
@router.get(
    "/my-children/{student_id}",
    response_model=UserResponse
)
def get_my_child_details(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Hakikisha mtumiaji ni mzazi
    if current_user.role != UserRole.PARENT:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only parents can access this resource"
        )

    # Hakikisha mzazi ana shule
    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Parent is not assigned to a school"
        )

    # Hakikisha uhusiano kati ya mzazi na mwanafunzi upo
    relationship = db.query(ParentStudent).filter(
        ParentStudent.school_id == current_user.school_id,
        ParentStudent.parent_id == current_user.id,
        ParentStudent.student_id == student_id
    ).first()

    if not relationship:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found or not linked to this parent"
        )

    # Pata taarifa za mwanafunzi
    student = db.query(User).filter(
        User.id == student_id,
        User.school_id == current_user.school_id,
        User.role == UserRole.STUDENT
    ).first()

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return student