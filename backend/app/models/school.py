from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum
from sqlalchemy.sql import func
import enum

from app.db.database import Base


# Aina za shule zinazotambuliwa na mfumo
class SchoolType(str, enum.Enum):
    PRIMARY = "PRIMARY"
    SECONDARY = "SECONDARY"
    BOTH = "BOTH"


# Hali ya usajili wa shule
class SchoolStatus(str, enum.Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


# School database model
class School(Base):
    __tablename__ = "schools"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(200), nullable=False)

    registration_number = Column(
        String(100),
        unique=True,
        nullable=False,
        index=True
    )

    school_type = Column(
        Enum(SchoolType, name="school_type_enum"),
        nullable=False
    )

    email = Column(String(255), unique=True, nullable=False)

    phone = Column(String(30), nullable=False)

    region = Column(String(100), nullable=False)

    district = Column(String(100), nullable=False)

    address = Column(String(255), nullable=True)

    status = Column(
        Enum(SchoolStatus, name="school_status_enum"),
        default=SchoolStatus.PENDING,
        nullable=False
    )

    is_active = Column(Boolean, default=True, nullable=False)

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