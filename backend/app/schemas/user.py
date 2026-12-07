from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from enum import Enum

from app.models.user import UserRole


# Roles ambazo SCHOOL_ADMIN anaruhusiwa kusajili
class SchoolManagedRole(str, Enum):
    HEAD_TEACHER = "HEAD_TEACHER"
    TEACHER = "TEACHER"
    ACCOUNTANT = "ACCOUNTANT"
    STUDENT = "STUDENT"
    PARENT = "PARENT"


# Schema ya kusajili mtumiaji wa shule
class SchoolUserCreate(BaseModel):
    full_name: str = Field(..., min_length=3, max_length=200)

    email: EmailStr

    phone: Optional[str] = Field(
        default=None,
        max_length=30
    )

    role: SchoolManagedRole


class UserCreate(BaseModel):
    full_name: str = Field(..., min_length=3, max_length=200)

    email: EmailStr

    phone: Optional[str] = Field(
        default=None,
        max_length=30
    )

    password: str = Field(
        ...,
        min_length=8,
        max_length=128
    )


class UserResponse(BaseModel):
    id: int
    school_id: Optional[int]
    full_name: str
    email: EmailStr
    phone: Optional[str]
    role: UserRole
    is_active: bool
    is_verified: bool
    must_change_password: bool

    model_config = {
        "from_attributes": True
    }


class UserLogin(BaseModel):
    email: EmailStr

    password: str = Field(
        ...,
        min_length=1,
        max_length=128
    )


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse
    
class PasswordChange(BaseModel):
    current_password: str = Field(..., min_length=1, max_length=128)
    new_password: str = Field(..., min_length=8, max_length=128)
    
class SchoolUserUpdate(BaseModel):
    full_name: Optional[str] = Field(
        default=None,
        min_length=3,
        max_length=200
    )

    email: Optional[EmailStr] = None

    phone: Optional[str] = Field(
        default=None,
        max_length=30
    )
    
class UserStatusUpdate(BaseModel):
    is_active: bool