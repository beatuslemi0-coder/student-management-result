from pydantic import BaseModel
from datetime import datetime


# Schema ya kuchapisha matokeo ya mtihani
class ResultPublicationCreate(BaseModel):

    exam_id: int


# Schema ya kuonyesha taarifa za uchapishaji
class ResultPublicationResponse(BaseModel):

    id: int

    school_id: int

    exam_id: int

    published_by: int

    published_at: datetime

    model_config = {
        "from_attributes": True
    }