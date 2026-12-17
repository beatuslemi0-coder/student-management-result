from sqlalchemy import (
    Column,
    Integer,
    Numeric,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint,
)

from sqlalchemy.sql import func

from app.db.database import Base


class ExamSubject(Base):
    __tablename__ = "exam_subjects"

    id = Column(Integer, primary_key=True, index=True)

    # Mtihani unaohusishwa na somo
    exam_id = Column(
        Integer,
        ForeignKey("exams.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Somo linalofanyiwa mtihani
    subject_id = Column(
        Integer,
        ForeignKey("subjects.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    # Alama za juu kabisa kwa somo hili
    maximum_marks = Column(
        Numeric(7, 2),
        nullable=False,
        default=100
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        # Somo haliwezi kuongezwa mara mbili kwenye mtihani mmoja
        UniqueConstraint(
            "exam_id",
            "subject_id",
            name="uq_exam_subject"
        ),

        # Alama za juu lazima ziwe zaidi ya sifuri
        CheckConstraint(
            "maximum_marks > 0",
            name="ck_exam_subject_maximum_marks_positive"
        ),
    )