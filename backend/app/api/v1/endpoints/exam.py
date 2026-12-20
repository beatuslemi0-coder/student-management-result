from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User, UserRole
from app.core.dependencies import get_current_user

from app.schemas.exam import (
    ExamCreate,
    ExamUpdate,
    ExamResponse,
)

from app.services.results_service import (
    create_exam,
    get_exams,
    get_exam_by_id,
    update_exam,
)


router = APIRouter(
    prefix="/exams",
    tags=["Exam Management"]
)


# Kuhakikisha mtumiaji ni SCHOOL_ADMIN
def verify_school_admin(current_user: User):

    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can manage exams."
        )

    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not linked to a school."
        )


# 1. Kutengeneza mtihani
@router.post(
    "",
    response_model=ExamResponse,
    status_code=status.HTTP_201_CREATED
)
def create_exam_endpoint(
    exam_data: ExamCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return create_exam(
            db=db,
            school_id=current_user.school_id,
            exam_data=exam_data
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


# 2. Kuangalia mitihani yote ya shule
@router.get(
    "",
    response_model=list[ExamResponse]
)
def get_exams_endpoint(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return get_exams(
            db=db,
            school_id=current_user.school_id
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


# 3. Kuangalia mtihani mmoja
@router.get(
    "/{exam_id}",
    response_model=ExamResponse
)
def get_exam_by_id_endpoint(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return get_exam_by_id(
            db=db,
            exam_id=exam_id,
            school_id=current_user.school_id
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


# 4. Kubadilisha taarifa za mtihani
@router.put(
    "/{exam_id}",
    response_model=ExamResponse
)
def update_exam_endpoint(
    exam_id: int,
    exam_data: ExamUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return update_exam(
            db=db,
            exam_id=exam_id,
            school_id=current_user.school_id,
            exam_data=exam_data
        )

    except ValueError as error:

        if "not found" in str(error).lower():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=str(error)
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )