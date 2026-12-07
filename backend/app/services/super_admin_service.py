from sqlalchemy.orm import Session

from app.models.school import School, SchoolStatus


def get_pending_schools(db: Session):

    # Tafuta shule zote ambazo bado hazijaidhinishwa
    schools = db.query(School).filter(
        School.status == SchoolStatus.PENDING
    ).all()

    return schools


def approve_school(db: Session, school_id: int):

    # Tafuta shule kwa kutumia ID
    school = db.query(School).filter(
        School.id == school_id
    ).first()

    # Hakikisha shule ipo
    if not school:
        raise ValueError("School not found")

    # Hakikisha shule haijaidhinishwa tayari
    if school.status != SchoolStatus.PENDING:
        raise ValueError("School is not pending approval")

    # Badilisha status kuwa APPROVED
    school.status = SchoolStatus.APPROVED

    db.commit()
    db.refresh(school)

    return school


def reject_school(db: Session, school_id: int):

    # Tafuta shule kwa kutumia ID
    school = db.query(School).filter(
        School.id == school_id
    ).first()

    # Hakikisha shule ipo
    if not school:
        raise ValueError("School not found")

    # Hakikisha shule bado inasubiri approval
    if school.status != SchoolStatus.PENDING:
        raise ValueError("School is not pending approval")

    # Badilisha status kuwa REJECTED
    school.status = SchoolStatus.REJECTED

    db.commit()
    db.refresh(school)

    return school