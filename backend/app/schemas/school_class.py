from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

from app.models.school_class import EducationLevel


# Schema ya kutengeneza darasa
class SchoolClassCreate(BaseModel):

    name: str = Field(..., min_length=1, max_length=100)

    education_level: EducationLevel


# Schema ya kubadilisha taarifa za darasa
class SchoolClassUpdate(BaseModel):

    name: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    education_level: Optional[EducationLevel] = None


# Schema ya kuonyesha taarifa za darasa
class SchoolClassResponse(BaseModel):

    id: int

    school_id: int

    name: str

    education_level: EducationLevel

    created_at: datetime

    updated_at: datetime

    model_config = {
        "from_attributes": True
    }