from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    Enum,
    UniqueConstraint,
)

from sqlalchemy.sql import func

from app.db.database import Base
from app.models.school_class import EducationLevel


class Subject(Base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True, index=True)

    # Shule inayomiliki somo
    school_id = Column(
        Integer,
        ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Jina la somo
    name = Column(String(150), nullable=False)

    # Mfano: MATH, ENG, PHY
    code = Column(String(30), nullable=False)

    # Kiwango cha elimu
    education_level = Column(
        Enum(
            EducationLevel,
            name="education_level_enum",
            create_type=False
        ),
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
        # Somo haliwezi kurudiwa kwa code ileile ndani ya kiwango
        UniqueConstraint(
            "school_id",
            "code",
            "education_level",
            name="uq_subject_school_code_level"
        ),
    )