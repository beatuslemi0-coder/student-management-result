from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User, UserRole
from app.core.dependencies import get_current_user

from app.schemas.school_class import (
    SchoolClassCreate,
    SchoolClassUpdate,
    SchoolClassResponse,
)

from app.services.results_service import (
    create_school_class,
    get_school_classes,
    get_school_class_by_id,
    update_school_class,
)


router = APIRouter(
    prefix="/school-classes",
    tags=["School Classes"]
)


# =====================================================
# HELPER: SCHOOL ADMIN AUTHORIZATION
# =====================================================

def verify_school_admin(current_user: User):

    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can manage school classes."
        )

    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not linked to a school."
        )


# =====================================================
# 1. CREATE SCHOOL CLASS
# =====================================================

@router.post(
    "",
    response_model=SchoolClassResponse,
    status_code=status.HTTP_201_CREATED
)
def create_school_class_endpoint(
    class_data: SchoolClassCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        school_class = create_school_class(
            db=db,
            school_id=current_user.school_id,
            class_data=class_data
        )

        return school_class

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


# =====================================================
# 2. GET ALL SCHOOL CLASSES
# =====================================================

@router.get(
    "",
    response_model=list[SchoolClassResponse]
)
def list_school_classes_endpoint(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        school_classes = get_school_classes(
            db=db,
            school_id=current_user.school_id
        )

        return school_classes

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


# =====================================================
# 3. GET SCHOOL CLASS BY ID
# =====================================================

@router.get(
    "/{class_id}",
    response_model=SchoolClassResponse
)
def get_school_class_endpoint(
    class_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        school_class = get_school_class_by_id(
            db=db,
            class_id=class_id,
            school_id=current_user.school_id
        )

        return school_class

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


# =====================================================
# 4. UPDATE SCHOOL CLASS
# =====================================================

@router.put(
    "/{class_id}",
    response_model=SchoolClassResponse
)
def update_school_class_endpoint(
    class_id: int,
    class_data: SchoolClassUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        school_class = update_school_class(
            db=db,
            class_id=class_id,
            school_id=current_user.school_id,
            class_data=class_data
        )

        return school_class

    except ValueError as error:
        error_message = str(error)

        if error_message == "Class not found in your school":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_message
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )