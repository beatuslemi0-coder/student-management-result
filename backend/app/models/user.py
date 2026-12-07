import enum

from sqlalchemy import (Column,Integer,String,Boolean,DateTime,ForeignKey,Enum,Index,text
)

from sqlalchemy.sql import func
from app.db.database import Base

class UserRole(str, enum.Enum):
    SUPER_ADMIN = "SUPER_ADMIN"
    SCHOOL_ADMIN = "SCHOOL_ADMIN"
    HEAD_TEACHER = "HEAD_TEACHER"
    TEACHER = "TEACHER"
    ACCOUNTANT = "ACCOUNTANT"
    STUDENT = "STUDENT"
    PARENT = "PARENT"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    school_id = Column(
        Integer,
        ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=True,
        index=True
    )

    full_name = Column(String(200), nullable=False)

    email = Column(
        String(255),
        unique=True,
        nullable=False,
        index=True
    )

    phone = Column(String(30), nullable=True)

    hashed_password = Column(String(255), nullable=False)

    role = Column(
        Enum(UserRole, name="user_role_enum"),
        nullable=False
    )

    is_active = Column(Boolean, default=True, nullable=False)

    is_verified = Column(Boolean, default=False, nullable=False)

    # Mtumiaji anatakiwa kubadilisha password akiingia mara ya kwanza
    must_change_password = Column(
        Boolean,
        default=False,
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
        # Shule moja haiwezi kuwa na SCHOOL_ADMIN zaidi ya mmoja
        Index(
            "uq_users_one_school_admin",
            "school_id",
            unique=True,
            postgresql_where=text("role = 'SCHOOL_ADMIN'")
        ),
    )