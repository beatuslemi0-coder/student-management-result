from pydantic import BaseModel, Field
from datetime import datetime
from decimal import Decimal
from typing import Optional

from app.models.student_result import ResultStatus


# Schema ya kuingiza matokeo ya mwanafunzi
class StudentResultCreate(BaseModel):

    exam_subject_id: int

    student_enrollment_id: int

    marks_obtained: Decimal = Field(
        ...,
        ge=0,
        max_digits=7,
        decimal_places=2
    )

    remarks: Optional[str] = None


# Schema ya kubadilisha matokeo
class StudentResultUpdate(BaseModel):

    marks_obtained: Optional[Decimal] = Field(
        default=None,
        ge=0,
        max_digits=7,
        decimal_places=2
    )

    remarks: Optional[str] = None


# Schema ya kuonyesha matokeo
class StudentResultResponse(BaseModel):

    id: int

    school_id: int

    exam_subject_id: int

    student_enrollment_id: int

    marks_obtained: Decimal

    remarks: Optional[str]
    
    review_comment: Optional[str]

    status: ResultStatus

    entered_by: int

    reviewed_by: Optional[int]

    reviewed_at: Optional[datetime]

    created_at: datetime

    updated_at: datetime

    model_config = {
        "from_attributes": True
    }