from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User, UserRole
from app.core.dependencies import get_current_user

from app.schemas.academic_year import (
    AcademicYearCreate,
    AcademicYearUpdate,
    AcademicYearResponse,
)

from app.services.results_service import (
    create_academic_year,
    get_academic_years,
    get_academic_year_by_id,
    update_academic_year,
)


router = APIRouter(
    prefix="/academic-years",
    tags=["Academic Years"]
)


# Kuhakikisha mtumiaji ni SCHOOL_ADMIN
def verify_school_admin(current_user: User):

    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can manage academic years."
        )

    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not linked to a school."
        )


# 1. Kutengeneza Academic Year
@router.post(
    "",
    response_model=AcademicYearResponse,
    status_code=status.HTTP_201_CREATED
)
def create_academic_year_endpoint(
    year_data: AcademicYearCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return create_academic_year(
            db=db,
            school_id=current_user.school_id,
            year_data=year_data
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


# 2. Kuangalia Academic Years zote
@router.get(
    "",
    response_model=list[AcademicYearResponse]
)
def get_academic_years_endpoint(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return get_academic_years(
            db=db,
            school_id=current_user.school_id
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


# 3. Kuangalia Academic Year moja
@router.get(
    "/{year_id}",
    response_model=AcademicYearResponse
)
def get_academic_year_by_id_endpoint(
    year_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return get_academic_year_by_id(
            db=db,
            year_id=year_id,
            school_id=current_user.school_id
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


# 4. Kubadilisha Academic Year
@router.put(
    "/{year_id}",
    response_model=AcademicYearResponse
)
def update_academic_year_endpoint(
    year_id: int,
    year_data: AcademicYearUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        return update_academic_year(
            db=db,
            year_id=year_id,
            school_id=current_user.school_id,
            year_data=year_data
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