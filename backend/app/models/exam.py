import enum

from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    ForeignKey,
    Enum,
    Text,
    UniqueConstraint,
    CheckConstraint,
)

from sqlalchemy.sql import func

from app.db.database import Base


# Aina za mitihani
class ExamType(str, enum.Enum):
    WEEKLY_TEST = "WEEKLY_TEST"
    MONTHLY_TEST = "MONTHLY_TEST"
    MIDTERM = "MIDTERM"
    TERMINAL = "TERMINAL"
    ANNUAL = "ANNUAL"
    MOCK = "MOCK"


# Hali ya mtihani
class ExamStatus(str, enum.Enum):
    DRAFT = "DRAFT"
    ONGOING = "ONGOING"
    COMPLETED = "COMPLETED"
    PUBLISHED = "PUBLISHED"


# Exam database model
class Exam(Base):
    __tablename__ = "exams"

    id = Column(Integer, primary_key=True, index=True)

    # Shule inayomiliki mtihani
    school_id = Column(
        Integer,
        ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Darasa linalofanya mtihani
    class_id = Column(
        Integer,
        ForeignKey("school_classes.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    # Mwaka wa masomo
    academic_year_id = Column(
        Integer,
        ForeignKey("academic_years.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    # Jina la mtihani
    name = Column(String(150), nullable=False)

    # Aina ya mtihani
    exam_type = Column(
        Enum(ExamType, name="exam_type_enum"),
        nullable=False
    )

    # Maelezo ya ziada
    description = Column(Text, nullable=True)

    # Tarehe za mtihani
    start_date = Column(Date, nullable=False)

    end_date = Column(Date, nullable=False)

    # Hali ya mtihani
    status = Column(
        Enum(ExamStatus, name="exam_status_enum"),
        default=ExamStatus.DRAFT,
        nullable=False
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

        # Mtihani hauwezi kurudiwa kwa jina lilelile
        # ndani ya darasa na mwaka huo wa masomo
        UniqueConstraint(
            "school_id",
            "class_id",
            "academic_year_id",
            "name",
            name="uq_exam_school_class_year_name"
        ),

        # Tarehe ya mwisho haiwezi kuwa kabla ya tarehe ya kuanza
        CheckConstraint(
            "end_date >= start_date",
            name="ck_exam_valid_dates"
        ),
    )