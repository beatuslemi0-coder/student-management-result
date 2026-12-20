from sqlalchemy import (
    Column,
    Integer,
    Numeric,
    String,
    Text,
    DateTime,
    ForeignKey,
    Enum,
    UniqueConstraint,
    CheckConstraint,
)

from sqlalchemy.sql import func
import enum

from app.db.database import Base


# Hali za matokeo ya mwanafunzi
class ResultStatus(str, enum.Enum):
    DRAFT = "DRAFT"
    SUBMITTED = "SUBMITTED"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


# Student Result database model
class StudentResult(Base):
    __tablename__ = "student_results"

    id = Column(Integer, primary_key=True, index=True)

    # Shule inayomiliki matokeo
    school_id = Column(
        Integer,
        ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Mtihani na somo husika
    exam_subject_id = Column(
        Integer,
        ForeignKey("exam_subjects.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Usajili wa mwanafunzi katika mwaka husika
    student_enrollment_id = Column(
        Integer,
        ForeignKey("student_enrollments.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Alama alizopata mwanafunzi
    marks_obtained = Column(
        Numeric(7, 2),
        nullable=False
    )

    # Maoni kuhusu matokeo
    remarks = Column(Text, nullable=True)
    
    review_comment = Column(Text, nullable=True)

    # Hali ya matokeo
    status = Column(
        Enum(ResultStatus, name="result_status_enum"),
        default=ResultStatus.DRAFT,
        nullable=False
    )

    # Mwalimu aliyeingiza matokeo
    entered_by = Column(
        Integer,
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False
    )

    # Head Teacher aliyekagua matokeo
    reviewed_by = Column(
        Integer,
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True
    )

    reviewed_at = Column(
        DateTime(timezone=True),
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    __table_args__ = (

        # Mwanafunzi hawezi kuwa na matokeo
        # zaidi ya moja kwa somo moja katika mtihani mmoja
        UniqueConstraint(
            "exam_subject_id",
            "student_enrollment_id",
            name="uq_student_result_exam_enrollment"
        ),

        # Alama haziwezi kuwa chini ya sifuri
        CheckConstraint(
            "marks_obtained >= 0",
            name="ck_student_result_marks_non_negative"
        ),
    )