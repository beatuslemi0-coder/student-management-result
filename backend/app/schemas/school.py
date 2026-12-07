from pydantic import BaseModel, EmailStr, Field
from typing import Optional

from app.models.school import SchoolType


class SchoolCreate(BaseModel):
    # Taarifa za shule
    name: str = Field(..., min_length=3, max_length=200)
    registration_number: str = Field(..., min_length=3, max_length=100)
    school_type: SchoolType
    email: EmailStr
    phone: str = Field(..., min_length=9, max_length=30)
    region: str = Field(..., min_length=2, max_length=100)
    district: str = Field(..., min_length=2, max_length=100)
    address: Optional[str] = Field(default=None, max_length=255)

    # Taarifa za SCHOOL_ADMIN
    admin_full_name: str = Field(..., min_length=3, max_length=200)
    admin_email: EmailStr
    admin_phone: Optional[str] = Field(default=None, max_length=30)
    admin_password: str = Field(..., min_length=8, max_length=128)


class SchoolResponse(BaseModel):
    id: int
    name: str
    registration_number: str
    school_type: SchoolType
    email: EmailStr
    phone: str
    region: str
    district: str
    address: Optional[str]
    status: str

    model_config = {
        "from_attributes": True
    }