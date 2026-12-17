from pydantic import BaseModel, Field, model_validator
from datetime import date, datetime
from typing import Optional

from app.models.academic_year import AcademicYearStatus


# Schema ya kutengeneza Academic Year
class AcademicYearCreate(BaseModel):

    name: str = Field(..., min_length=4, max_length=20)

    start_date: date

    end_date: date

    status: AcademicYearStatus = AcademicYearStatus.UPCOMING

    @model_validator(mode="after")
    def validate_dates(self):
        if self.end_date < self.start_date:
            raise ValueError("End date cannot be before start date")
        return self


# Schema ya kubadilisha Academic Year
class AcademicYearUpdate(BaseModel):

    name: Optional[str] = Field(
        default=None,
        min_length=4,
        max_length=20
    )

    start_date: Optional[date] = None

    end_date: Optional[date] = None

    status: Optional[AcademicYearStatus] = None


# Schema ya kuonyesha Academic Year
class AcademicYearResponse(BaseModel):

    id: int

    school_id: int

    name: str

    start_date: date

    end_date: date

    status: AcademicYearStatus

    created_at: datetime

    updated_at: datetime

    model_config = {
        "from_attributes": True
    }