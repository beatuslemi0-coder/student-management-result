from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    DateTime,
    ForeignKey,
    Enum,
    UniqueConstraint,
    CheckConstraint,
)

from sqlalchemy.sql import func

from app.db.database import Base
from app.models.school_class import EducationLevel


# Grading Scale database model
class GradingScale(Base):
    __tablename__ = "grading_scales"

    id = Column(Integer, primary_key=True, index=True)

    # Shule inayomiliki grading system
    school_id = Column(
        Integer,
        ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Kiwango cha elimu
    education_level = Column(
        Enum(
            EducationLevel,
            name="education_level_enum",
            create_type=False
        ),
        nullable=False
    )

    # Jina la grade, mfano A, B, C, D, F
    grade = Column(String(10), nullable=False)

    # Asilimia ya chini ya grade
    minimum_percentage = Column(
        Numeric(5, 2),
        nullable=False
    )

    # Asilimia ya juu ya grade
    maximum_percentage = Column(
        Numeric(5, 2),
        nullable=False
    )

    # Pointi za grade
    points = Column(
        Numeric(5, 2),
        nullable=True
    )

    # Maelezo ya ufaulu
    remarks = Column(String(150), nullable=True)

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

        # Grade haiwezi kurudiwa kwa kiwango kilekile
        # ndani ya shule moja
        UniqueConstraint(
            "school_id",
            "education_level",
            "grade",
            name="uq_grading_scale_school_level_grade"
        ),

        # Asilimia lazima ziwe kati ya 0 na 100
        CheckConstraint(
            "minimum_percentage >= 0 AND maximum_percentage <= 100",
            name="ck_grading_percentage_range"
        ),

        # Minimum haiwezi kuzidi maximum
        CheckConstraint(
            "minimum_percentage <= maximum_percentage",
            name="ck_grading_min_max"
        ),
    )