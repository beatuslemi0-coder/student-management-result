from sqlalchemy.orm import Session

from app.models.school import SchoolStatus
from app.models.user import User, UserRole
from app.models.school_class import SchoolClass
from app.models.subject import Subject
from app.models.academic_year import AcademicYear, AcademicYearStatus
from app.models.teacher_assignment import TeacherAssignment

from app.schemas.teacher_assignment import (
    TeacherAssignmentCreate,
    TeacherAssignmentUpdate,
    TeacherAssignmentStatusUpdate,
)

from app.services.results_service import (
    validate_approved_school,
    validate_school_education_level,
)


# =====================================================
# HELPER: VALIDATE TEACHER ASSIGNMENT DATA
# =====================================================

def validate_teacher_assignment_data(
    db: Session,
    school_id: int,
    teacher_id: int,
    class_id: int,
    subject_id: int,
    academic_year_id: int,
):
    # Hakikisha shule imeidhinishwa
    school = validate_approved_school(db, school_id)

    # Tafuta mwalimu
    teacher = db.query(User).filter(
        User.id == teacher_id,
        User.school_id == school_id,
        User.role == UserRole.TEACHER,
        User.is_active.is_(True),
    ).first()

    if not teacher:
        raise ValueError(
            "Teacher does not exist, is inactive, or does not belong to this school."
        )

    # Tafuta darasa
    school_class = db.query(SchoolClass).filter(
        SchoolClass.id == class_id,
        SchoolClass.school_id == school_id,
    ).first()

    if not school_class:
        raise ValueError(
            "Class does not exist or does not belong to this school."
        )

    # Hakikisha kiwango cha darasa kinaendana na shule
    validate_school_education_level(
        school,
        school_class.education_level
    )

    # Tafuta somo
    subject = db.query(Subject).filter(
        Subject.id == subject_id,
        Subject.school_id == school_id,
    ).first()

    if not subject:
        raise ValueError(
            "Subject does not exist or does not belong to this school."
        )

    # Hakikisha somo linaendana na darasa
    if subject.education_level != school_class.education_level:
        raise ValueError(
            "Subject education level does not match the class education level."
        )

    # Tafuta mwaka wa masomo
    academic_year = db.query(AcademicYear).filter(
        AcademicYear.id == academic_year_id,
        AcademicYear.school_id == school_id,
    ).first()

    if not academic_year:
        raise ValueError(
            "Academic year does not exist or does not belong to this school."
        )

    if academic_year.status == AcademicYearStatus.COMPLETED:
        raise ValueError(
            "Cannot assign a teacher to a completed academic year."
        )

    return teacher, school_class, subject, academic_year


# =====================================================
# CREATE TEACHER ASSIGNMENT
# =====================================================

def create_teacher_assignment(
    db: Session,
    school_id: int,
    assignment_data: TeacherAssignmentCreate,
):

    validate_teacher_assignment_data(
        db=db,
        school_id=school_id,
        teacher_id=assignment_data.teacher_id,
        class_id=assignment_data.class_id,
        subject_id=assignment_data.subject_id,
        academic_year_id=assignment_data.academic_year_id,
    )

    # Zuia assignment inayojirudia
    existing_assignment = db.query(TeacherAssignment).filter(
        TeacherAssignment.school_id == school_id,
        TeacherAssignment.teacher_id == assignment_data.teacher_id,
        TeacherAssignment.class_id == assignment_data.class_id,
        TeacherAssignment.subject_id == assignment_data.subject_id,
        TeacherAssignment.academic_year_id == assignment_data.academic_year_id,
    ).first()

    if existing_assignment:
        raise ValueError(
            "This teacher assignment already exists."
        )

    # Tengeneza assignment
    assignment = TeacherAssignment(
        school_id=school_id,
        teacher_id=assignment_data.teacher_id,
        class_id=assignment_data.class_id,
        subject_id=assignment_data.subject_id,
        academic_year_id=assignment_data.academic_year_id,
        is_active=True,
    )

    db.add(assignment)
    db.commit()
    db.refresh(assignment)

    return assignment


# =====================================================
# GET ALL TEACHER ASSIGNMENTS
# =====================================================

def get_teacher_assignments(
    db: Session,
    school_id: int,
):

    return db.query(TeacherAssignment).filter(
        TeacherAssignment.school_id == school_id
    ).order_by(
        TeacherAssignment.created_at.desc()
    ).all()


# =====================================================
# GET TEACHER ASSIGNMENT BY ID
# =====================================================

def get_teacher_assignment_by_id(
    db: Session,
    assignment_id: int,
    school_id: int,
):

    assignment = db.query(TeacherAssignment).filter(
        TeacherAssignment.id == assignment_id,
        TeacherAssignment.school_id == school_id,
    ).first()

    if not assignment:
        raise ValueError("Teacher assignment not found.")

    return assignment


# =====================================================
# GET ASSIGNMENTS FOR A SPECIFIC TEACHER
# =====================================================

def get_teacher_assignments_by_teacher(
    db: Session,
    teacher_id: int,
    school_id: int,
):

    return db.query(TeacherAssignment).filter(
        TeacherAssignment.teacher_id == teacher_id,
        TeacherAssignment.school_id == school_id,
    ).order_by(
        TeacherAssignment.created_at.desc()
    ).all()


# =====================================================
# UPDATE TEACHER ASSIGNMENT
# =====================================================

def update_teacher_assignment(
    db: Session,
    assignment_id: int,
    school_id: int,
    assignment_data: TeacherAssignmentUpdate,
):

    assignment = get_teacher_assignment_by_id(
        db,
        assignment_id,
        school_id,
    )

    # Pata data mpya zilizotumwa
    update_data = assignment_data.model_dump(
        exclude_unset=True,
        exclude_none=True,
    )

    # Unganisha data mpya na zilizopo
    teacher_id = update_data.get(
        "teacher_id",
        assignment.teacher_id
    )

    class_id = update_data.get(
        "class_id",
        assignment.class_id
    )

    subject_id = update_data.get(
        "subject_id",
        assignment.subject_id
    )

    academic_year_id = update_data.get(
        "academic_year_id",
        assignment.academic_year_id
    )

    # Validate data zote
    validate_teacher_assignment_data(
        db=db,
        school_id=school_id,
        teacher_id=teacher_id,
        class_id=class_id,
        subject_id=subject_id,
        academic_year_id=academic_year_id,
    )

    # Hakikisha hakuna assignment nyingine inayofanana
    duplicate = db.query(TeacherAssignment).filter(
        TeacherAssignment.school_id == school_id,
        TeacherAssignment.teacher_id == teacher_id,
        TeacherAssignment.class_id == class_id,
        TeacherAssignment.subject_id == subject_id,
        TeacherAssignment.academic_year_id == academic_year_id,
        TeacherAssignment.id != assignment_id,
    ).first()

    if duplicate:
        raise ValueError(
            "Another teacher assignment with these details already exists."
        )

    # Fanya update
    for field, value in update_data.items():
        setattr(assignment, field, value)

    db.commit()
    db.refresh(assignment)

    return assignment


# =====================================================
# UPDATE TEACHER ASSIGNMENT STATUS
# =====================================================

def update_teacher_assignment_status(
    db: Session,
    assignment_id: int,
    school_id: int,
    status_data: TeacherAssignmentStatusUpdate,
):

    assignment = get_teacher_assignment_by_id(
        db,
        assignment_id,
        school_id,
    )

    assignment.is_active = status_data.is_active

    db.commit()
    db.refresh(assignment)

    return assignment