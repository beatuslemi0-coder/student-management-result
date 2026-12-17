import enum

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


# Viwango vya elimu vinavyotambuliwa na mfumo
class EducationLevel(str, enum.Enum):
    PRIMARY = "PRIMARY"
    SECONDARY = "SECONDARY"


# School Class database model
class SchoolClass(Base):
    __tablename__ = "school_classes"

    id = Column(Integer, primary_key=True, index=True)

    # Shule inayomiliki darasa
    school_id = Column(
        Integer,
        ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Mfano: Standard 1, Standard 2, Form 1
    name = Column(String(100), nullable=False)

    # Kiwango cha elimu
    education_level = Column(
        Enum(EducationLevel, name="education_level_enum"),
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
        # Shule haiwezi kuwa na madarasa mawili yenye jina na kiwango sawa
        UniqueConstraint(
            "school_id",
            "name",
            "education_level",
            name="uq_school_class_name_level"
        ),
    )