from sqlalchemy import (
    Column,
    Integer,
    DateTime,
    ForeignKey,
    UniqueConstraint,
)

from sqlalchemy.sql import func

from app.db.database import Base


# Result Publication database model
class ResultPublication(Base):
    __tablename__ = "result_publications"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # Shule inayomiliki matokeo
    school_id = Column(
        Integer,
        ForeignKey("schools.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Mtihani ambao matokeo yake yanachapishwa
    exam_id = Column(
        Integer,
        ForeignKey("exams.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Mtumiaji aliyechapisha matokeo
    published_by = Column(
        Integer,
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False
    )

    # Tarehe na muda wa uchapishaji
    published_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        # Mtihani mmoja unaruhusiwa kuwa na rekodi moja ya uchapishaji
        UniqueConstraint(
            "exam_id",
            name="uq_result_publication_exam"
        ),
    )