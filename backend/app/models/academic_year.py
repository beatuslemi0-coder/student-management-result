import enum

from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    ForeignKey,
    Enum,
    UniqueConstraint,
    CheckConstraint,
)

from sqlalchemy.sql import func

from app.db.database import Base


# Hali za mwaka wa masomo
class AcademicYearStatus(str, enum.Enum):
    UPCOMING = "UPCOMING"
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"


# Academic Year database model
class AcademicYear(Base):
    __tablename__ = "academic_years"

    id = Column(Integer, primary_key=True, index=True)

    # Shule inayomiliki mwaka huu wa masomo
    school_id = Column(
        Integer,
        ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Mfano: 2027
    name = Column(String(20), nullable=False)

    start_date = Column(Date, nullable=False)

    end_date = Column(Date, nullable=False)

    # Hali ya mwaka wa masomo
    status = Column(
        Enum(
            AcademicYearStatus,
            name="academic_year_status_enum"
        ),
        default=AcademicYearStatus.UPCOMING,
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

        # Shule haiwezi kuwa na Academic Year mbili zenye jina moja
        UniqueConstraint(
            "school_id",
            "name",
            name="uq_academic_year_school_name"
        ),

        # Tarehe ya mwisho haiwezi kuwa kabla ya tarehe ya kuanza
        CheckConstraint(
            "end_date >= start_date",
            name="ck_academic_year_valid_dates"
        ),
    )