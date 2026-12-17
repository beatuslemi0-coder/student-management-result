from pydantic import BaseModel
from datetime import datetime
from typing import Optional

from app.models.student_enrollment import EnrollmentStatus


# Schema ya kumsajili mwanafunzi kwenye darasa
class StudentEnrollmentCreate(BaseModel):

    student_id: int

    class_id: int

    academic_year_id: int

    status: EnrollmentStatus = EnrollmentStatus.ACTIVE


# Schema ya kubadilisha taarifa za usajili
class StudentEnrollmentUpdate(BaseModel):

    class_id: Optional[int] = None

    status: Optional[EnrollmentStatus] = None


# Schema ya kuonyesha taarifa za usajili
class StudentEnrollmentResponse(BaseModel):

    id: int

    school_id: int

    student_id: int

    class_id: int

    academic_year_id: int

    status: EnrollmentStatus

    enrolled_at: datetime

    created_at: datetime

    updated_at: datetime

    model_config = {
        "from_attributes": True
    }