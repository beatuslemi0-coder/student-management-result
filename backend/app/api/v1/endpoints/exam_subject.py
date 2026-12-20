from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User, UserRole
from app.core.dependencies import get_current_user

from app.schemas.exam_subject import (
    ExamSubjectCreate,
    ExamSubjectUpdate,
    ExamSubjectResponse,
)

from app.services.results_service import (
    create_exam_subject,
    get_exam_subjects,
    get_exam_subject_by_id,
    update_exam_subject,
)


router = APIRouter(
    tags=["Exam Subject Management"]
)


# Kuhakikisha mtumiaji ni SCHOOL_ADMIN
def verify_school_admin(current_user: User):

    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can manage exam subjects."
        )

    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not linked to a school."
        )


# 1. Kuongeza somo kwenye mtihani
@router.post(
    "/exams/{exam_id}/subjects",
    response_model=ExamSubjectResponse,
    status_code=status.HTTP_201_CREATED
)
def create_exam_subject_endpoint(
    exam_id: int,
    exam_subject_data: ExamSubjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return create_exam_subject(
            db=db,
            exam_id=exam_id,
            school_id=current_user.school_id,
            exam_subject_data=exam_subject_data
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


# 2. Kuangalia masomo yote ya mtihani
@router.get(
    "/exams/{exam_id}/subjects",
    response_model=list[ExamSubjectResponse]
)
def get_exam_subjects_endpoint(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return get_exam_subjects(
            db=db,
            exam_id=exam_id,
            school_id=current_user.school_id
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


# 3. Kuangalia somo moja ndani ya mtihani
@router.get(
    "/exam-subjects/{exam_subject_id}",
    response_model=ExamSubjectResponse
)
def get_exam_subject_by_id_endpoint(
    exam_subject_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return get_exam_subject_by_id(
            db=db,
            exam_subject_id=exam_subject_id,
            school_id=current_user.school_id
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


# 4. Kubadilisha maximum marks
@router.put(
    "/exam-subjects/{exam_subject_id}",
    response_model=ExamSubjectResponse
)
def update_exam_subject_endpoint(
    exam_subject_id: int,
    exam_subject_data: ExamSubjectUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return update_exam_subject(
            db=db,
            exam_subject_id=exam_subject_id,
            school_id=current_user.school_id,
            exam_subject_data=exam_subject_data
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )