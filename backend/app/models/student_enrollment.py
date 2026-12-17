import enum

from sqlalchemy import (
    Column,
    Integer,
    DateTime,
    ForeignKey,
    Enum,
    UniqueConstraint,
)

from sqlalchemy.sql import func

from app.db.database import Base


# Hali ya usajili wa mwanafunzi
class EnrollmentStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    TRANSFERRED = "TRANSFERRED"


# Student Enrollment database model
class StudentEnrollment(Base):
    __tablename__ = "student_enrollments"

    id = Column(Integer, primary_key=True, index=True)

    # Shule anayosomea mwanafunzi
    school_id = Column(
        Integer,
        ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Utambulisho wa mwanafunzi
    student_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Darasa alilosajiliwa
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

    # Hali ya usajili
    status = Column(
        Enum(EnrollmentStatus, name="enrollment_status_enum"),
        default=EnrollmentStatus.ACTIVE,
        nullable=False
    )

    enrolled_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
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
        # Mwanafunzi hawezi kusajiliwa mara mbili katika darasa moja na mwaka wa masomo
        UniqueConstraint(
            "school_id",
            "student_id",
            "academic_year_id",
            name="uq_student_school_academic_year"
        ),
    )