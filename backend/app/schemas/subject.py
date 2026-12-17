from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

from app.models.school_class import EducationLevel


# Schema ya kutengeneza somo
class SubjectCreate(BaseModel):

    name: str = Field(..., min_length=2, max_length=100)

    code: str = Field(..., min_length=1, max_length=20)

    education_level: EducationLevel


# Schema ya kubadilisha taarifa za somo
class SubjectUpdate(BaseModel):

    name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    code: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=20
    )

    education_level: Optional[EducationLevel] = None


# Schema ya kuonyesha taarifa za somo
class SubjectResponse(BaseModel):

    id: int

    school_id: int

    name: str

    code: str

    education_level: EducationLevel

    created_at: datetime

    updated_at: datetime

    model_config = {
        "from_attributes": True
    }