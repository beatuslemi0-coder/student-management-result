from pydantic import BaseModel, Field
from datetime import datetime
from decimal import Decimal


# Schema ya kuunganisha somo na mtihani
class ExamSubjectCreate(BaseModel):

    subject_id: int

    maximum_marks: Decimal = Field(
        ...,
        gt=0,
        max_digits=7,
        decimal_places=2
    )


# Schema ya kubadilisha taarifa za somo kwenye mtihani
class ExamSubjectUpdate(BaseModel):

    maximum_marks: Decimal = Field(
        ...,
        gt=0,
        max_digits=7,
        decimal_places=2
    )


# Schema ya kuonyesha taarifa za somo kwenye mtihani
class ExamSubjectResponse(BaseModel):

    id: int

    exam_id: int

    subject_id: int

    maximum_marks: Decimal

    created_at: datetime

    model_config = {
        "from_attributes": True
    }