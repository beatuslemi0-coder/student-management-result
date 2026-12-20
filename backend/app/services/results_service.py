from datetime import datetime, timezone
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.school import School, SchoolStatus
from app.models.academic_year import AcademicYear, AcademicYearStatus
from app.schemas.academic_year import AcademicYearCreate, AcademicYearUpdate
from app.models.school_class import SchoolClass, EducationLevel
from app.schemas.school_class import SchoolClassCreate, SchoolClassUpdate

from app.models.subject import Subject
from app.schemas.subject import SubjectCreate, SubjectUpdate


from app.models.student_enrollment import StudentEnrollment, EnrollmentStatus
from app.models.user import User, UserRole
from app.models.school_class import SchoolClass
from app.models.academic_year import AcademicYear
from app.schemas.student_enrollment import (
    StudentEnrollmentCreate,
    StudentEnrollmentUpdate
)


from app.models.exam import Exam
from app.schemas.exam import ExamCreate, ExamUpdate

from app.models.exam_subject import ExamSubject
from app.schemas.exam_subject import ExamSubjectCreate, ExamSubjectUpdate
from app.models.student_result import StudentResult, ResultStatus
from app.schemas.student_result import StudentResultCreate, StudentResultUpdate

from app.models.student_result import StudentResult, ResultStatus
from app.schemas.student_result import StudentResultCreate, StudentResultUpdate

from app.models.grading_scale import GradingScale
from app.schemas.grading_scale import (
    GradingScaleCreate,
    GradingScaleUpdate
)

from app.models.result_publication import ResultPublication
from app.schemas.result_publication import ResultPublicationCreate
from app.models.exam import ExamStatus
from app.models.teacher_assignment import TeacherAssignment


# =====================================================
# VALIDATE TEACHER ASSIGNMENT FOR RESULT ENTRY
# =====================================================

def validate_teacher_result_assignment(
    db: Session,
    teacher_id: int,
    school_id: int,
    class_id: int,
    subject_id: int,
    academic_year_id: int
):
    # Tafuta assignment ya mwalimu
    assignment = db.query(TeacherAssignment).filter(
        TeacherAssignment.teacher_id == teacher_id,
        TeacherAssignment.school_id == school_id,
        TeacherAssignment.class_id == class_id,
        TeacherAssignment.subject_id == subject_id,
        TeacherAssignment.academic_year_id == academic_year_id,
        TeacherAssignment.is_active.is_(True)
    ).first()

    # Zuia mwalimu asiye na assignment husika
    if not assignment:
        raise ValueError(
            "You are not assigned to teach this subject in this class and academic year."
        )

    return assignment


# Kuhakikisha shule ipo na imeidhinishwa
def validate_approved_school(db: Session, school_id: int):

    school = db.query(School).filter(
        School.id == school_id,
        School.status == SchoolStatus.APPROVED,
        School.is_active == True
    ).first()

    if not school:
        raise ValueError("School not found, inactive or not approved")

    return school


# Kuhakikisha tarehe za mwaka wa masomo hazigongani
def validate_academic_year_dates(
    db: Session,
    school_id: int,
    start_date,
    end_date,
    exclude_id: int = None
):

    query = db.query(AcademicYear).filter(
        AcademicYear.school_id == school_id,
        AcademicYear.start_date <= end_date,
        AcademicYear.end_date >= start_date
    )

    if exclude_id is not None:
        query = query.filter(
            AcademicYear.id != exclude_id
        )

    overlapping_year = query.first()

    if overlapping_year:
        raise ValueError(
            "Academic year dates overlap with an existing academic year"
        )


# Kutengeneza mwaka mpya wa masomo
def create_academic_year(
    db: Session,
    school_id: int,
    year_data: AcademicYearCreate
):

    validate_approved_school(db, school_id)

    # Zuia majina yanayojirudia ndani ya shule moja
    existing_year = db.query(AcademicYear).filter(
        AcademicYear.school_id == school_id,
        AcademicYear.name == year_data.name
    ).first()

    if existing_year:
        raise ValueError("Academic year name already exists")

    # Zuia miaka ya masomo kugongana
    validate_academic_year_dates(
        db,
        school_id,
        year_data.start_date,
        year_data.end_date
    )

    # Hakikisha hakuna mwaka mwingine ACTIVE
    if year_data.status == AcademicYearStatus.ACTIVE:

        active_year = db.query(AcademicYear).filter(
            AcademicYear.school_id == school_id,
            AcademicYear.status == AcademicYearStatus.ACTIVE
        ).first()

        if active_year:
            raise ValueError(
                "Another academic year is already active"
            )

    try:

        new_year = AcademicYear(
            school_id=school_id,
            name=year_data.name,
            start_date=year_data.start_date,
            end_date=year_data.end_date,
            status=year_data.status
        )

        db.add(new_year)
        db.commit()
        db.refresh(new_year)

        return new_year

    except IntegrityError:

        db.rollback()

        raise ValueError(
            "Academic year creation failed. Check duplicate records."
        )

    except Exception:

        db.rollback()
        raise


# Kupata miaka yote ya masomo ya shule
def get_academic_years(
    db: Session,
    school_id: int
):

    validate_approved_school(db, school_id)

    years = db.query(AcademicYear).filter(
        AcademicYear.school_id == school_id
    ).order_by(
        AcademicYear.start_date.desc()
    ).all()

    return years


# Kupata mwaka mmoja wa masomo
def get_academic_year_by_id(
    db: Session,
    year_id: int,
    school_id: int
):

    validate_approved_school(db, school_id)

    academic_year = db.query(AcademicYear).filter(
        AcademicYear.id == year_id,
        AcademicYear.school_id == school_id
    ).first()

    if not academic_year:
        raise ValueError("Academic year not found in your school")

    return academic_year


# Kubadilisha taarifa za mwaka wa masomo
def update_academic_year(
    db: Session,
    year_id: int,
    school_id: int,
    year_data: AcademicYearUpdate
):

    academic_year = get_academic_year_by_id(
        db,
        year_id,
        school_id
    )

    update_data = year_data.model_dump(
        exclude_unset=True
    )

    # Hakikisha jina halijawekwa kuwa tupu
    if "name" in update_data:

        if update_data["name"] is None:
            raise ValueError("Academic year name cannot be empty")

        existing_year = db.query(AcademicYear).filter(
            AcademicYear.school_id == school_id,
            AcademicYear.name == update_data["name"],
            AcademicYear.id != year_id
        ).first()

        if existing_year:
            raise ValueError("Academic year name already exists")

    # Pata tarehe mpya au zilizopo
    new_start_date = update_data.get(
        "start_date",
        academic_year.start_date
    )

    new_end_date = update_data.get(
        "end_date",
        academic_year.end_date
    )

    if new_start_date is None or new_end_date is None:
        raise ValueError("Academic year dates cannot be empty")

    if new_end_date < new_start_date:
        raise ValueError("End date cannot be before start date")

    # Hakikisha tarehe hazigongani
    validate_academic_year_dates(
        db,
        school_id,
        new_start_date,
        new_end_date,
        exclude_id=year_id
    )

    # Zuia kuwa na miaka miwili ACTIVE
    new_status = update_data.get(
        "status",
        academic_year.status
    )

    if new_status == AcademicYearStatus.ACTIVE:

        active_year = db.query(AcademicYear).filter(
            AcademicYear.school_id == school_id,
            AcademicYear.status == AcademicYearStatus.ACTIVE,
            AcademicYear.id != year_id
        ).first()

        if active_year:
            raise ValueError(
                "Another academic year is already active"
            )

    try:

        for field, value in update_data.items():
            setattr(academic_year, field, value)

        db.commit()
        db.refresh(academic_year)

        return academic_year

    except IntegrityError:

        db.rollback()

        raise ValueError("Academic year update failed")

    except Exception:

        db.rollback()
        raise
    
# =====================================================
# SCHOOL CLASS SERVICES
# =====================================================



# Kuhakikisha aina ya darasa inaruhusiwa na shule
def validate_school_education_level(school, education_level):

    if school.school_type == "PRIMARY":
        if education_level != EducationLevel.PRIMARY:
            raise ValueError(
                "This school can only create PRIMARY classes"
            )

    elif school.school_type == "SECONDARY":
        if education_level != EducationLevel.SECONDARY:
            raise ValueError(
                "This school can only create SECONDARY classes"
            )


# Kutengeneza darasa jipya
def create_school_class(
    db: Session,
    school_id: int,
    class_data: SchoolClassCreate
):

    school = validate_approved_school(db, school_id)

    validate_school_education_level(
        school,
        class_data.education_level
    )

    existing_class = db.query(SchoolClass).filter(
        SchoolClass.school_id == school_id,
        SchoolClass.name == class_data.name,
        SchoolClass.education_level == class_data.education_level
    ).first()

    if existing_class:
        raise ValueError("This class already exists in your school")

    try:

        new_class = SchoolClass(
            school_id=school_id,
            name=class_data.name,
            education_level=class_data.education_level
        )

        db.add(new_class)
        db.commit()
        db.refresh(new_class)

        return new_class

    except IntegrityError:

        db.rollback()
        raise ValueError("School class creation failed")

    except Exception:

        db.rollback()
        raise


# Kupata madarasa yote ya shule
def get_school_classes(
    db: Session,
    school_id: int
):

    validate_approved_school(db, school_id)

    return db.query(SchoolClass).filter(
        SchoolClass.school_id == school_id
    ).order_by(
        SchoolClass.name.asc()
    ).all()


# Kupata darasa kwa ID
def get_school_class_by_id(
    db: Session,
    class_id: int,
    school_id: int
):

    validate_approved_school(db, school_id)

    school_class = db.query(SchoolClass).filter(
        SchoolClass.id == class_id,
        SchoolClass.school_id == school_id
    ).first()

    if not school_class:
        raise ValueError("Class not found in your school")

    return school_class


# Kubadilisha taarifa za darasa
def update_school_class(
    db: Session,
    class_id: int,
    school_id: int,
    class_data: SchoolClassUpdate
):

    school_class = get_school_class_by_id(
        db,
        class_id,
        school_id
    )

    update_data = class_data.model_dump(
        exclude_unset=True
    )

    new_name = update_data.get(
        "name",
        school_class.name
    )

    new_level = update_data.get(
        "education_level",
        school_class.education_level
    )

    if new_name is None:
        raise ValueError("Class name cannot be empty")

    school = validate_approved_school(db, school_id)

    validate_school_education_level(
        school,
        new_level
    )

    existing_class = db.query(SchoolClass).filter(
        SchoolClass.school_id == school_id,
        SchoolClass.name == new_name,
        SchoolClass.education_level == new_level,
        SchoolClass.id != class_id
    ).first()

    if existing_class:
        raise ValueError("This class already exists in your school")

    try:

        for field, value in update_data.items():
            setattr(school_class, field, value)

        db.commit()
        db.refresh(school_class)

        return school_class

    except IntegrityError:

        db.rollback()
        raise ValueError("School class update failed")

    except Exception:

        db.rollback()
        raise
    
# ==========================================
# SUBJECT SERVICES
# ==========================================


def create_subject(db: Session, school_id: int, subject_data: SubjectCreate):
    # Hakikisha shule ipo na imeidhinishwa
    school = validate_approved_school(db, school_id)

    # Hakikisha education level inaruhusiwa na aina ya shule
    validate_school_education_level(school, subject_data.education_level)

    # Angalia kama subject code tayari imetumika
    existing_subject = db.query(Subject).filter(
        Subject.school_id == school_id,
        Subject.code == subject_data.code,
        Subject.education_level == subject_data.education_level
    ).first()

    if existing_subject:
        raise ValueError("Subject code already exists for this education level.")

    # Angalia kama jina la subject tayari lipo
    existing_name = db.query(Subject).filter(
        Subject.school_id == school_id,
        Subject.name == subject_data.name,
        Subject.education_level == subject_data.education_level
    ).first()

    if existing_name:
        raise ValueError("Subject name already exists for this education level.")

    # Tengeneza subject mpya
    new_subject = Subject(
        school_id=school_id,
        name=subject_data.name,
        code=subject_data.code,
        education_level=subject_data.education_level
    )

    db.add(new_subject)

    try:
        db.commit()
        db.refresh(new_subject)
        return new_subject
    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to create subject. Subject code or name may already exist.")


def get_subjects(db: Session, school_id: int):
    return db.query(Subject).filter(
        Subject.school_id == school_id
    ).order_by(Subject.name.asc()).all()


def get_subject_by_id(db: Session, subject_id: int, school_id: int):
    subject = db.query(Subject).filter(
        Subject.id == subject_id,
        Subject.school_id == school_id
    ).first()

    if not subject:
        raise ValueError("Subject not found.")

    return subject


def update_subject(
    db: Session,
    subject_id: int,
    school_id: int,
    subject_data: SubjectUpdate
):
    subject = get_subject_by_id(db, subject_id, school_id)

    school = validate_approved_school(db, school_id)

    update_data = subject_data.model_dump(exclude_unset=True)

    # Tumia values mpya au zilizopo
    new_name = update_data.get("name", subject.name)
    new_code = update_data.get("code", subject.code)
    new_level = update_data.get("education_level", subject.education_level)

    # Hakikisha education level inaruhusiwa
    validate_school_education_level(school, new_level)

    # Hakikisha hakuna subject nyingine yenye code hiyo
    existing_code = db.query(Subject).filter(
        Subject.school_id == school_id,
        Subject.code == new_code,
        Subject.education_level == new_level,
        Subject.id != subject_id
    ).first()

    if existing_code:
        raise ValueError("Another subject already uses this code.")

    # Hakikisha hakuna subject nyingine yenye jina hilo
    existing_name = db.query(Subject).filter(
        Subject.school_id == school_id,
        Subject.name == new_name,
        Subject.education_level == new_level,
        Subject.id != subject_id
    ).first()

    if existing_name:
        raise ValueError("Another subject already uses this name.")

    # Hifadhi mabadiliko
    for field, value in update_data.items():
        setattr(subject, field, value)

    try:
        db.commit()
        db.refresh(subject)
        return subject
    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to update subject.")
    
# ==========================================
# STUDENT ENROLLMENT SERVICES
# ==========================================


def create_student_enrollment(
    db: Session,
    school_id: int,
    enrollment_data: StudentEnrollmentCreate
):
    # Hakikisha shule imeidhinishwa
    validate_approved_school(db, school_id)

    # Hakikisha mwanafunzi yupo kwenye shule husika
    student = db.query(User).filter(
        User.id == enrollment_data.student_id,
        User.school_id == school_id,
        User.role == UserRole.STUDENT,
        User.is_active == True
    ).first()

    if not student:
        raise ValueError("Student not found or inactive in this school.")

    # Hakikisha darasa lipo kwenye shule husika
    school_class = db.query(SchoolClass).filter(
        SchoolClass.id == enrollment_data.class_id,
        SchoolClass.school_id == school_id
    ).first()

    if not school_class:
        raise ValueError("Class not found in this school.")

    # Hakikisha mwaka wa masomo upo kwenye shule husika
    academic_year = db.query(AcademicYear).filter(
        AcademicYear.id == enrollment_data.academic_year_id,
        AcademicYear.school_id == school_id
    ).first()

    if not academic_year:
        raise ValueError("Academic year not found in this school.")

    # Hakikisha hakuna enrollment nyingine ya mwanafunzi mwaka huo
    existing_enrollment = db.query(StudentEnrollment).filter(
        StudentEnrollment.school_id == school_id,
        StudentEnrollment.student_id == enrollment_data.student_id,
        StudentEnrollment.academic_year_id == enrollment_data.academic_year_id
    ).first()

    if existing_enrollment:
        raise ValueError(
            "Student is already enrolled in this academic year."
        )

    # Tengeneza enrollment mpya
    new_enrollment = StudentEnrollment(
        school_id=school_id,
        student_id=enrollment_data.student_id,
        class_id=enrollment_data.class_id,
        academic_year_id=enrollment_data.academic_year_id,
        status=enrollment_data.status
    )

    db.add(new_enrollment)

    try:
        db.commit()
        db.refresh(new_enrollment)
        return new_enrollment
    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to create student enrollment.")


def get_student_enrollments(db: Session, school_id: int):
    # Hakikisha shule imeidhinishwa
    validate_approved_school(db, school_id)

    return db.query(StudentEnrollment).filter(
        StudentEnrollment.school_id == school_id
    ).order_by(StudentEnrollment.id.desc()).all()


def get_student_enrollment_by_id(
    db: Session,
    enrollment_id: int,
    school_id: int
):
    # Hakikisha shule imeidhinishwa
    validate_approved_school(db, school_id)

    enrollment = db.query(StudentEnrollment).filter(
        StudentEnrollment.id == enrollment_id,
        StudentEnrollment.school_id == school_id
    ).first()

    if not enrollment:
        raise ValueError("Student enrollment not found.")

    return enrollment

def update_student_enrollment(
    db: Session,
    enrollment_id: int,
    school_id: int,
    enrollment_data: StudentEnrollmentUpdate
):
    enrollment = get_student_enrollment_by_id(
        db,
        enrollment_id,
        school_id
    )

    update_data = enrollment_data.model_dump(exclude_unset=True)

    # Hakikisha darasa jipya ni la shule husika
    if "class_id" in update_data:
        school_class = db.query(SchoolClass).filter(
            SchoolClass.id == update_data["class_id"],
            SchoolClass.school_id == school_id
        ).first()

        if not school_class:
            raise ValueError("Class not found in this school.")

    # Hifadhi mabadiliko
    for field, value in update_data.items():
        setattr(enrollment, field, value)

    try:
        db.commit()
        db.refresh(enrollment)
        return enrollment
    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to update student enrollment.")
    
# ==========================================
# EXAM SERVICES
# ==========================================

def create_exam(
    db: Session,
    school_id: int,
    exam_data: ExamCreate
):
    # Hakikisha shule imeidhinishwa
    validate_approved_school(db, school_id)

    # Hakikisha darasa lipo kwenye shule husika
    school_class = db.query(SchoolClass).filter(
        SchoolClass.id == exam_data.class_id,
        SchoolClass.school_id == school_id
    ).first()

    if not school_class:
        raise ValueError("Class not found in this school.")

    # Hakikisha mwaka wa masomo upo kwenye shule husika
    academic_year = db.query(AcademicYear).filter(
        AcademicYear.id == exam_data.academic_year_id,
        AcademicYear.school_id == school_id
    ).first()

    if not academic_year:
        raise ValueError("Academic year not found in this school.")

    # Hakikisha tarehe za mtihani ziko sahihi
    if exam_data.end_date < exam_data.start_date:
        raise ValueError("Exam end date cannot be before start date.")

    # Angalia kama jina la mtihani tayari lipo kwenye darasa na mwaka huo
    existing_exam = db.query(Exam).filter(
        Exam.school_id == school_id,
        Exam.class_id == exam_data.class_id,
        Exam.academic_year_id == exam_data.academic_year_id,
        Exam.name == exam_data.name
    ).first()

    if existing_exam:
        raise ValueError("Exam with this name already exists for this class and academic year.")

    # Tengeneza mtihani mpya
    new_exam = Exam(
        school_id=school_id,
        class_id=exam_data.class_id,
        academic_year_id=exam_data.academic_year_id,
        name=exam_data.name,
        exam_type=exam_data.exam_type,
        description=exam_data.description,
        start_date=exam_data.start_date,
        end_date=exam_data.end_date,
        status=exam_data.status
    )

    db.add(new_exam)

    try:
        db.commit()
        db.refresh(new_exam)
        return new_exam
    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to create exam. Check the exam information.")


def get_exams(db: Session, school_id: int):
    validate_approved_school(db, school_id)
    return db.query(Exam).filter(
        Exam.school_id == school_id
    ).order_by(Exam.start_date.desc()).all()


def get_exam_by_id(
    db: Session,
    exam_id: int,
    school_id: int
):
    validate_approved_school(db, school_id)
    exam = db.query(Exam).filter(
        Exam.id == exam_id,
        Exam.school_id == school_id
    ).first()

    if not exam:
        raise ValueError("Exam not found.")

    return exam


def update_exam(
    db: Session,
    exam_id: int,
    school_id: int,
    exam_data: ExamUpdate
):
    exam = get_exam_by_id(db, exam_id, school_id)

    update_data = exam_data.model_dump(exclude_unset=True)

    # Pata values mpya au zilizopo
    new_class_id = update_data.get("class_id", exam.class_id)
    new_year_id = update_data.get("academic_year_id", exam.academic_year_id)
    new_name = update_data.get("name", exam.name)
    new_start_date = update_data.get("start_date", exam.start_date)
    new_end_date = update_data.get("end_date", exam.end_date)

    # Hakikisha darasa ni la shule husika
    school_class = db.query(SchoolClass).filter(
        SchoolClass.id == new_class_id,
        SchoolClass.school_id == school_id
    ).first()

    if not school_class:
        raise ValueError("Class not found in this school.")

    # Hakikisha mwaka wa masomo ni wa shule husika
    academic_year = db.query(AcademicYear).filter(
        AcademicYear.id == new_year_id,
        AcademicYear.school_id == school_id
    ).first()

    if not academic_year:
        raise ValueError("Academic year not found in this school.")

    # Hakikisha tarehe ziko sahihi
    if new_end_date < new_start_date:
        raise ValueError("Exam end date cannot be before start date.")

    # Hakikisha hakuna mtihani mwingine wenye jina hilo
    existing_exam = db.query(Exam).filter(
        Exam.school_id == school_id,
        Exam.class_id == new_class_id,
        Exam.academic_year_id == new_year_id,
        Exam.name == new_name,
        Exam.id != exam_id
    ).first()

    if existing_exam:
        raise ValueError("Another exam with this name already exists.")

    # Hifadhi mabadiliko
    for field, value in update_data.items():
        setattr(exam, field, value)

    try:
        db.commit()
        db.refresh(exam)
        return exam
    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to update exam.")
    
# ==========================================
# EXAM SUBJECT SERVICES
# ==========================================


def create_exam_subject(
    db: Session,
    exam_id: int,
    school_id: int,
    exam_subject_data: ExamSubjectCreate
):
    # Hakikisha shule imeidhinishwa
    validate_approved_school(db, school_id)

    # Hakikisha mtihani upo kwenye shule husika
    exam = db.query(Exam).filter(
        Exam.id == exam_id,
        Exam.school_id == school_id
    ).first()

    if not exam:
        raise ValueError("Exam not found in this school.")

    # Hakikisha somo lipo kwenye shule husika
    subject = db.query(Subject).filter(
        Subject.id == exam_subject_data.subject_id,
        Subject.school_id == school_id
    ).first()

    if not subject:
        raise ValueError("Subject not found in this school.")

    # Hakikisha education level ya somo inalingana na darasa
    school_class = db.query(SchoolClass).filter(
        SchoolClass.id == exam.class_id,
        SchoolClass.school_id == school_id
    ).first()

    if not school_class:
        raise ValueError("Exam class not found.")

    if subject.education_level != school_class.education_level:
        raise ValueError(
            "Subject education level does not match the exam class."
        )

    # Hakikisha maximum marks ni zaidi ya sifuri
    if exam_subject_data.maximum_marks <= 0:
        raise ValueError("Maximum marks must be greater than zero.")

    # Angalia kama somo tayari limeongezwa kwenye mtihani
    existing_exam_subject = db.query(ExamSubject).filter(
        ExamSubject.exam_id == exam_id,
        ExamSubject.subject_id == exam_subject_data.subject_id
    ).first()

    if existing_exam_subject:
        raise ValueError("This subject has already been added to the exam.")

    # Tengeneza exam subject
    new_exam_subject = ExamSubject(
        exam_id=exam_id,
        subject_id=exam_subject_data.subject_id,
        maximum_marks=exam_subject_data.maximum_marks
    )

    db.add(new_exam_subject)

    try:
        db.commit()
        db.refresh(new_exam_subject)
        return new_exam_subject

    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to add subject to exam.")

def get_exam_subjects(db: Session, exam_id: int, school_id: int):
    # Hakikisha mtihani ni wa shule husika
    exam = get_exam_by_id(db, exam_id, school_id)

    return db.query(ExamSubject).filter(
        ExamSubject.exam_id == exam.id
    ).all()


def get_exam_subject_by_id(
    db: Session,
    exam_subject_id: int,
    school_id: int
):
    exam_subject = db.query(ExamSubject).join(
        Exam,
        Exam.id == ExamSubject.exam_id
    ).filter(
        ExamSubject.id == exam_subject_id,
        Exam.school_id == school_id
    ).first()

    if not exam_subject:
        raise ValueError("Exam subject not found.")

    return exam_subject


def update_exam_subject(
    db: Session,
    exam_subject_id: int,
    school_id: int,
    exam_subject_data: ExamSubjectUpdate
):
    exam_subject = get_exam_subject_by_id(
        db,
        exam_subject_id,
        school_id
    )

    update_data = exam_subject_data.model_dump(exclude_unset=True)

    # Hakikisha maximum marks ni zaidi ya sifuri
    if "maximum_marks" in update_data:
        if update_data["maximum_marks"] <= 0:
            raise ValueError("Maximum marks must be greater than zero.")

    # Hifadhi mabadiliko
    for field, value in update_data.items():
        setattr(exam_subject, field, value)

    try:
        db.commit()
        db.refresh(exam_subject)
        return exam_subject
    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to update exam subject.")
    
# ==========================================
# STUDENT RESULT SERVICES
# ==========================================


def create_student_result(
    db: Session,
    school_id: int,
    entered_by: int,
    result_data: StudentResultCreate
):
    # Hakikisha shule imeidhinishwa
    validate_approved_school(db, school_id)

    # Tafuta Exam Subject
    exam_subject = db.query(ExamSubject).join(
        Exam,
        Exam.id == ExamSubject.exam_id
    ).filter(
        ExamSubject.id == result_data.exam_subject_id,
        Exam.school_id == school_id
    ).first()

    if not exam_subject:
        raise ValueError("Exam subject not found in this school.")

    # Hakikisha mtihani haujachapishwa
    exam = db.query(Exam).filter(
        Exam.id == exam_subject.exam_id,
        Exam.school_id == school_id
    ).first()

    if exam.status == "PUBLISHED":
        raise ValueError("Cannot enter results for a published exam.")
    
    # Hakikisha mwalimu amepangiwa somo na darasa la mtihani
    validate_teacher_result_assignment(
        db=db,
        teacher_id=entered_by,
        school_id=school_id,
        class_id=exam.class_id,
        subject_id=exam_subject.subject_id,
        academic_year_id=exam.academic_year_id
    )

    # Hakikisha enrollment ipo kwenye shule husika
    enrollment = db.query(StudentEnrollment).filter(
        StudentEnrollment.id == result_data.student_enrollment_id,
        StudentEnrollment.school_id == school_id
    ).first()

    if not enrollment:
        raise ValueError("Student enrollment not found in this school.")

    # Hakikisha enrollment inahusiana na darasa na mwaka wa mtihani
    if enrollment.class_id != exam.class_id:
        raise ValueError("Student is not enrolled in the exam class.")

    if enrollment.academic_year_id != exam.academic_year_id:
        raise ValueError("Student enrollment does not match the exam academic year.")

    # Hakikisha mwanafunzi yupo kwenye hali ya ACTIVE
    if enrollment.status != EnrollmentStatus.ACTIVE:
        raise ValueError("Student enrollment is not active.")

    # Hakikisha alama hazizidi maximum marks
    if result_data.marks_obtained > exam_subject.maximum_marks:
        raise ValueError(
            f"Marks cannot exceed {exam_subject.maximum_marks}."
        )

    # Angalia kama matokeo tayari yapo
    existing_result = db.query(StudentResult).filter(
        StudentResult.exam_subject_id == result_data.exam_subject_id,
        StudentResult.student_enrollment_id == result_data.student_enrollment_id
    ).first()

    if existing_result:
        raise ValueError("Results for this student and subject already exist.")

    # Tengeneza matokeo mapya
    new_result = StudentResult(
        school_id=school_id,
        exam_subject_id=result_data.exam_subject_id,
        student_enrollment_id=result_data.student_enrollment_id,
        marks_obtained=result_data.marks_obtained,
        remarks=result_data.remarks,
        status=ResultStatus.DRAFT,
        entered_by=entered_by
    )

    db.add(new_result)

    try:
        db.commit()
        db.refresh(new_result)
        return new_result
    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to create student result.")


def get_student_results(db: Session, school_id: int):
    return db.query(StudentResult).filter(
        StudentResult.school_id == school_id
    ).order_by(StudentResult.id.desc()).all()


def get_student_result_by_id(
    db: Session,
    result_id: int,
    school_id: int
):
    result = db.query(StudentResult).filter(
        StudentResult.id == result_id,
        StudentResult.school_id == school_id
    ).first()

    if not result:
        raise ValueError("Student result not found.")

    return result


def update_student_result(
    db: Session,
    result_id: int,
    school_id: int,
    result_data: StudentResultUpdate
):
    result = get_student_result_by_id(
        db,
        result_id,
        school_id
    )

    # Matokeo yaliyoidhinishwa hayawezi kubadilishwa
    if result.status not in [ResultStatus.DRAFT, ResultStatus.REJECTED]:
        raise ValueError(
            "Only DRAFT or REJECTED results can be updated."
        )

    update_data = result_data.model_dump(exclude_unset=True)

    # Hakikisha alama mpya hazizidi maximum marks
    if "marks_obtained" in update_data:
        exam_subject = db.query(ExamSubject).join(
            Exam,
            Exam.id == ExamSubject.exam_id
        ).filter(
            ExamSubject.id == result.exam_subject_id,
            Exam.school_id == school_id
        ).first()

        if not exam_subject:
            raise ValueError("Exam subject not found.")

        if update_data["marks_obtained"] > exam_subject.maximum_marks:
            raise ValueError(
                f"Marks cannot exceed {exam_subject.maximum_marks}."
            )

    # Hifadhi mabadiliko
    for field, value in update_data.items():
        setattr(result, field, value)

    try:
        db.commit()
        db.refresh(result)
        return result
    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to update student result.")
    
# =====================================================
# SUBMIT STUDENT RESULT
# =====================================================

def submit_student_result(
    db: Session,
    result_id: int,
    school_id: int,
    teacher_id: int
):
    # Tafuta matokeo ya mwanafunzi
    result = get_student_result_by_id(
        db=db,
        result_id=result_id,
        school_id=school_id
    )

    # Hakikisha mwalimu ndiye aliyeingiza matokeo
    if result.entered_by != teacher_id:
        raise ValueError(
            "You can only submit results entered by you."
        )

    # Hakikisha matokeo yako kwenye DRAFT
    if result.status != ResultStatus.DRAFT:
        raise ValueError(
            "Only DRAFT results can be submitted."
        )

    # Badilisha status kuwa SUBMITTED
    result.status = ResultStatus.SUBMITTED

    try:
        db.commit()
        db.refresh(result)

        return result

    except IntegrityError:
        db.rollback()

        raise ValueError(
            "Unable to submit student result."
        )
     
 # =====================================================
# APPROVE INDIVIDUAL STUDENT RESULT
# =====================================================

def approve_student_result(
    db: Session,
    result_id: int,
    school_id: int,
    head_teacher_id: int
):
    # Tafuta matokeo ndani ya shule husika
    result = get_student_result_by_id(
        db=db,
        result_id=result_id,
        school_id=school_id
    )

    # Hakikisha matokeo yamewasilishwa na Teacher
    if result.status != ResultStatus.SUBMITTED:
        raise ValueError(
            "Only SUBMITTED results can be approved."
        )

    # Hakikisha reviewer ni Head Teacher wa shule hiyo
    head_teacher = db.query(User).filter(
        User.id == head_teacher_id,
        User.school_id == school_id,
        User.role == UserRole.HEAD_TEACHER,
        User.is_active.is_(True)
    ).first()

    if not head_teacher:
        raise ValueError(
            "Invalid Head Teacher for this school."
        )

    # Idhinisha matokeo
    result.status = ResultStatus.APPROVED

    # Hifadhi taarifa za Head Teacher aliyekagua
    result.reviewed_by = head_teacher_id
    result.reviewed_at = datetime.now(timezone.utc)

    # Ondoa maoni ya rejection yaliyopita
    result.review_comment = None

    try:
        db.commit()
        db.refresh(result)

        return result

    except IntegrityError:
        db.rollback()

        raise ValueError(
            "Unable to approve student result."
        ) 
        
# =====================================================
# REJECT INDIVIDUAL STUDENT RESULT
# =====================================================

def reject_student_result(
    db: Session,
    result_id: int,
    school_id: int,
    head_teacher_id: int,
    review_comment: str
):
    # Hakikisha sababu ya rejection haiko tupu
    if not review_comment or not review_comment.strip():
        raise ValueError(
            "Rejection reason is required."
        )

    # Tafuta matokeo ndani ya shule husika
    result = get_student_result_by_id(
        db=db,
        result_id=result_id,
        school_id=school_id
    )

    # Hakikisha matokeo yamewasilishwa na Teacher
    if result.status != ResultStatus.SUBMITTED:
        raise ValueError(
            "Only SUBMITTED results can be rejected."
        )

    # Hakikisha reviewer ni Head Teacher wa shule hiyo
    head_teacher = db.query(User).filter(
        User.id == head_teacher_id,
        User.school_id == school_id,
        User.role == UserRole.HEAD_TEACHER,
        User.is_active.is_(True)
    ).first()

    if not head_teacher:
        raise ValueError(
            "Invalid Head Teacher for this school."
        )

    # Kataa matokeo
    result.status = ResultStatus.REJECTED

    # Hifadhi taarifa za Head Teacher
    result.reviewed_by = head_teacher_id
    result.reviewed_at = datetime.now(timezone.utc)

    # Hifadhi sababu ya rejection
    result.review_comment = review_comment.strip()

    try:
        db.commit()
        db.refresh(result)

        return result

    except IntegrityError:
        db.rollback()

        raise ValueError(
            "Unable to reject student result."
        )
      
    
# ==========================================
# GRADING SCALE SERVICES
# ==========================================


def validate_grading_range(
    db: Session,
    school_id: int,
    education_level: EducationLevel,
    minimum_percentage,
    maximum_percentage,
    exclude_id: int = None
):
    # Hakikisha minimum haizidi maximum
    if minimum_percentage > maximum_percentage:
        raise ValueError(
            "Minimum percentage cannot exceed maximum percentage."
        )

    # Tafuta grading scales za kiwango hicho cha elimu
    query = db.query(GradingScale).filter(
        GradingScale.school_id == school_id,
        GradingScale.education_level == education_level
    )

    if exclude_id is not None:
        query = query.filter(GradingScale.id != exclude_id)

    existing_scales = query.all()

    # Zuia grading ranges zinazopishana
    for scale in existing_scales:
        if (
            minimum_percentage <= scale.maximum_percentage
            and maximum_percentage >= scale.minimum_percentage
        ):
            raise ValueError(
                f"Grading range overlaps with existing grade {scale.grade}."
            )


def create_grading_scale(
    db: Session,
    school_id: int,
    grading_data: GradingScaleCreate
):
    # Hakikisha shule imeidhinishwa
    school = validate_approved_school(db, school_id)

    # Hakikisha education level inaruhusiwa na shule
    validate_school_education_level(
        school,
        grading_data.education_level
    )

    # Angalia kama grade tayari ipo
    existing_grade = db.query(GradingScale).filter(
        GradingScale.school_id == school_id,
        GradingScale.education_level == grading_data.education_level,
        GradingScale.grade == grading_data.grade
    ).first()

    if existing_grade:
        raise ValueError(
            "This grade already exists for this education level."
        )

    # Hakikisha grading range haipishani na nyingine
    validate_grading_range(
        db=db,
        school_id=school_id,
        education_level=grading_data.education_level,
        minimum_percentage=grading_data.minimum_percentage,
        maximum_percentage=grading_data.maximum_percentage
    )

    # Tengeneza grading scale mpya
    new_grading_scale = GradingScale(
        school_id=school_id,
        education_level=grading_data.education_level,
        grade=grading_data.grade,
        minimum_percentage=grading_data.minimum_percentage,
        maximum_percentage=grading_data.maximum_percentage,
        points=grading_data.points,
        remarks=grading_data.remarks
    )

    db.add(new_grading_scale)

    try:
        db.commit()
        db.refresh(new_grading_scale)
        return new_grading_scale

    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to create grading scale.")


def get_grading_scales(
    db: Session,
    school_id: int
):
    return db.query(GradingScale).filter(
        GradingScale.school_id == school_id
    ).order_by(
        GradingScale.education_level,
        GradingScale.minimum_percentage.desc()
    ).all()


def get_grading_scale_by_id(
    db: Session,
    grading_scale_id: int,
    school_id: int
):
    grading_scale = db.query(GradingScale).filter(
        GradingScale.id == grading_scale_id,
        GradingScale.school_id == school_id
    ).first()

    if not grading_scale:
        raise ValueError("Grading scale not found.")

    return grading_scale


def update_grading_scale(
    db: Session,
    grading_scale_id: int,
    school_id: int,
    grading_data: GradingScaleUpdate
):
    grading_scale = get_grading_scale_by_id(
        db,
        grading_scale_id,
        school_id
    )

    # Pata taarifa mpya au zilizopo
    update_data = grading_data.model_dump(exclude_unset=True)

    new_grade = update_data.get(
        "grade",
        grading_scale.grade
    )

    new_minimum = update_data.get(
        "minimum_percentage",
        grading_scale.minimum_percentage
    )

    new_maximum = update_data.get(
        "maximum_percentage",
        grading_scale.maximum_percentage
    )

    # Hakikisha grade haijatumika na grading scale nyingine
    existing_grade = db.query(GradingScale).filter(
        GradingScale.school_id == school_id,
        GradingScale.education_level == grading_scale.education_level,
        GradingScale.grade == new_grade,
        GradingScale.id != grading_scale_id
    ).first()

    if existing_grade:
        raise ValueError(
            "Another grading scale already uses this grade."
        )

    # Hakikisha percentage ranges hazipishani
    validate_grading_range(
        db=db,
        school_id=school_id,
        education_level=grading_scale.education_level,
        minimum_percentage=new_minimum,
        maximum_percentage=new_maximum,
        exclude_id=grading_scale_id
    )

    # Hifadhi mabadiliko
    for field, value in update_data.items():
        setattr(grading_scale, field, value)

    try:
        db.commit()
        db.refresh(grading_scale)
        return grading_scale

    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to update grading scale.")
    
# ==========================================
# RESULT PUBLICATION SERVICES
# ==========================================




def publish_exam_results(
    db: Session,
    school_id: int,
    published_by: int,
    publication_data: ResultPublicationCreate
):
    # Hakikisha shule imeidhinishwa
    validate_approved_school(db, school_id)

    # Hakikisha mtihani upo kwenye shule husika
    exam = get_exam_by_id(
        db,
        publication_data.exam_id,
        school_id
    )

    # Zuia kuchapisha mtihani ambao tayari umechapishwa
    if exam.status == ExamStatus.PUBLISHED:
        raise ValueError("Exam results have already been published.")

    # Hakikisha mtihani una masomo
    exam_subjects = db.query(ExamSubject).filter(
        ExamSubject.exam_id == exam.id
    ).all()

    if not exam_subjects:
        raise ValueError("Cannot publish results. Exam has no subjects.")

    # Hakikisha kila somo lina matokeo
    for exam_subject in exam_subjects:

        results = db.query(StudentResult).filter(
            StudentResult.exam_subject_id == exam_subject.id,
            StudentResult.school_id == school_id
        ).all()

        if not results:
            raise ValueError(
                f"No results entered for exam subject ID {exam_subject.id}."
            )

        # Hakikisha matokeo yote yameidhinishwa
        for result in results:
            if result.status != ResultStatus.APPROVED:
                raise ValueError(
                    "All student results must be approved before publication."
                )

    # Angalia kama publication record tayari ipo
    existing_publication = db.query(ResultPublication).filter(
        ResultPublication.exam_id == exam.id
    ).first()

    if existing_publication:
        raise ValueError("Results for this exam have already been published.")

    # Tengeneza publication record
    new_publication = ResultPublication(
        school_id=school_id,
        exam_id=exam.id,
        published_by=published_by
    )

    # Badilisha hali ya mtihani kuwa PUBLISHED
    exam.status = ExamStatus.PUBLISHED

    db.add(new_publication)

    try:
        db.commit()
        db.refresh(new_publication)
        return new_publication

    except IntegrityError:
        db.rollback()
        raise ValueError("Unable to publish exam results.")


def get_result_publications(
    db: Session,
    school_id: int
):
    return db.query(ResultPublication).filter(
        ResultPublication.school_id == school_id
    ).order_by(
        ResultPublication.published_at.desc()
    ).all()


def get_result_publication_by_id(
    db: Session,
    publication_id: int,
    school_id: int
):
    publication = db.query(ResultPublication).filter(
        ResultPublication.id == publication_id,
        ResultPublication.school_id == school_id
    ).first()

    if not publication:
        raise ValueError("Result publication not found.")

    return publication


def get_exam_publication(
    db: Session,
    exam_id: int,
    school_id: int
):
    # Hakikisha mtihani ni wa shule husika
    get_exam_by_id(db, exam_id, school_id)

    publication = db.query(ResultPublication).filter(
        ResultPublication.exam_id == exam_id,
        ResultPublication.school_id == school_id
    ).first()

    if not publication:
        raise ValueError("Results for this exam have not been published.")

    return publication