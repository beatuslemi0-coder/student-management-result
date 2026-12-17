from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional


# Schema ya kutengeneza Teacher Assignment
class TeacherAssignmentCreate(BaseModel):

    teacher_id: int = Field(gt=0)
    class_id: int = Field(gt=0)
    subject_id: int = Field(gt=0)
    academic_year_id: int = Field(gt=0)


# Schema ya kubadilisha Teacher Assignment
class TeacherAssignmentUpdate(BaseModel):

    teacher_id: Optional[int] = Field(default=None, gt=0)
    class_id: Optional[int] = Field(default=None, gt=0)
    subject_id: Optional[int] = Field(default=None, gt=0)
    academic_year_id: Optional[int] = Field(default=None, gt=0)


# Schema ya kubadilisha hali ya Assignment
class TeacherAssignmentStatusUpdate(BaseModel):

    is_active: bool


# Schema ya kurudisha taarifa za Teacher Assignment
class TeacherAssignmentResponse(BaseModel):

    id: int
    school_id: int
    teacher_id: int
    class_id: int
    subject_id: int
    academic_year_id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)