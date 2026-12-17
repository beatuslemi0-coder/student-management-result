from pydantic import BaseModel, Field, model_validator
from datetime import datetime
from decimal import Decimal
from typing import Optional

from app.models.school_class import EducationLevel


# Schema ya kutengeneza grading scale
class GradingScaleCreate(BaseModel):

    education_level: EducationLevel

    grade: str = Field(
        ...,
        min_length=1,
        max_length=5
    )

    minimum_percentage: Decimal = Field(
        ...,
        ge=0,
        le=100,
        max_digits=5,
        decimal_places=2
    )

    maximum_percentage: Decimal = Field(
        ...,
        ge=0,
        le=100,
        max_digits=5,
        decimal_places=2
    )

    points: Optional[Decimal] = Field(
        default=None,
        ge=0,
        max_digits=5,
        decimal_places=2
    )

    remarks: Optional[str] = None

    @model_validator(mode="after")
    def validate_percentage_range(self):
        if self.minimum_percentage > self.maximum_percentage:
            raise ValueError(
                "Minimum percentage cannot exceed maximum percentage"
            )
        return self


# Schema ya kubadilisha grading scale
class GradingScaleUpdate(BaseModel):

    grade: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=5
    )

    minimum_percentage: Optional[Decimal] = Field(
        default=None,
        ge=0,
        le=100,
        max_digits=5,
        decimal_places=2
    )

    maximum_percentage: Optional[Decimal] = Field(
        default=None,
        ge=0,
        le=100,
        max_digits=5,
        decimal_places=2
    )

    points: Optional[Decimal] = Field(
        default=None,
        ge=0,
        max_digits=5,
        decimal_places=2
    )

    remarks: Optional[str] = None


# Schema ya kuonyesha grading scale
class GradingScaleResponse(BaseModel):

    id: int

    school_id: int

    education_level: EducationLevel

    grade: str

    minimum_percentage: Decimal

    maximum_percentage: Decimal

    points: Optional[Decimal]

    remarks: Optional[str]

    created_at: datetime

    updated_at: datetime

    model_config = {
        "from_attributes": True
    }