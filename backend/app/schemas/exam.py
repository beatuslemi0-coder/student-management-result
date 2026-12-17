from pydantic import BaseModel, Field, model_validator
from datetime import date, datetime
from typing import Optional

from app.models.exam import ExamType, ExamStatus


# Schema ya kutengeneza mtihani
class ExamCreate(BaseModel):

    class_id: int

    academic_year_id: int

    name: str = Field(..., min_length=2, max_length=150)

    exam_type: ExamType

    description: Optional[str] = None

    start_date: date

    end_date: date

    status: ExamStatus = ExamStatus.DRAFT

    @model_validator(mode="after")
    def validate_dates(self):
        if self.end_date < self.start_date:
            raise ValueError("End date cannot be before start date")
        return self


# Schema ya kubadilisha taarifa za mtihani
class ExamUpdate(BaseModel):

    class_id: Optional[int] = None

    academic_year_id: Optional[int] = None

    name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=150
    )

    exam_type: Optional[ExamType] = None

    description: Optional[str] = None

    start_date: Optional[date] = None

    end_date: Optional[date] = None

    status: Optional[ExamStatus] = None


# Schema ya kuonyesha taarifa za mtihani
class ExamResponse(BaseModel):

    id: int

    school_id: int

    class_id: int

    academic_year_id: int

    name: str

    exam_type: ExamType

    description: Optional[str]

    start_date: date

    end_date: date

    status: ExamStatus

    created_at: datetime

    updated_at: datetime

    model_config = {
        "from_attributes": True
    }