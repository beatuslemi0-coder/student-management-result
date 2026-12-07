from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.school import SchoolCreate, SchoolResponse
from app.services.auth_service import register_school
from app.schemas.user import UserLogin, TokenResponse, PasswordChange, UserResponse
from app.services.auth_service import login_user, change_user_password
from app.core.dependencies import get_authenticated_user
from app.models.user import User
from fastapi.security import OAuth2PasswordRequestForm


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register-school",
    response_model=SchoolResponse,
    status_code=status.HTTP_201_CREATED
)
def register_school_endpoint(
    school_data: SchoolCreate,
    db: Session = Depends(get_db)
):
    try:
        new_school = register_school(db, school_data)

        return new_school

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )
        
@router.post("/login", response_model=TokenResponse)
def login_endpoint(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    login_data = UserLogin(
        email=form_data.username,
        password=form_data.password
    )

    try:
        return login_user(db, login_data)
    except ValueError as error:
        raise HTTPException(
            status_code=401,
            detail=str(error)
        )
        
@router.post("/change-password")
def change_password_endpoint(
    password_data: PasswordChange,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    try:
        updated_user = change_user_password(
            db=db,
            current_user=current_user,
            current_password=password_data.current_password,
            new_password=password_data.new_password
        )

        return {
            "message": "Password changed successfully",
            "user": UserResponse.model_validate(updated_user)
        }

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )