from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.school import SchoolResponse
from app.services.super_admin_service import (
    get_pending_schools,
    approve_school,
    reject_school
)
from app.core.dependencies import get_current_super_admin

router = APIRouter(
    prefix="/super-admin",
    tags=["Super Admin"]
)


@router.get(
    "/pending-schools",
    response_model=list[SchoolResponse]
)
def list_pending_schools(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_super_admin)
):
    return get_pending_schools(db)


@router.put(
    "/approve-school/{school_id}",
    response_model=SchoolResponse
)
def approve_school_endpoint(
    school_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_super_admin)
):
    try:
        return approve_school(db, school_id)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


@router.put(
    "/reject-school/{school_id}",
    response_model=SchoolResponse
)
def reject_school_endpoint(
    school_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_super_admin)
):
    try:
        return reject_school(db, school_id)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )