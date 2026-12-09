from pydantic import BaseModel, Field
from datetime import datetime


# Schema ya kuunganisha mzazi na mwanafunzi
class ParentStudentCreate(BaseModel):

    parent_id: int = Field(..., gt=0)

    student_id: int = Field(..., gt=0)


# Schema ya kuonyesha relationship
class ParentStudentResponse(BaseModel):

    id: int

    school_id: int

    parent_id: int

    student_id: int

    created_at: datetime

    model_config = {
        "from_attributes": True
    }