from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User, UserRole
from app.core.dependencies import get_current_user

from app.schemas.teacher_assignment import (
    TeacherAssignmentCreate,
    TeacherAssignmentUpdate,
    TeacherAssignmentStatusUpdate,
    TeacherAssignmentResponse,
)

from app.services.teacher_assignment_service import (
    create_teacher_assignment,
    get_teacher_assignments,
    get_teacher_assignment_by_id,
    get_teacher_assignments_by_teacher,
    update_teacher_assignment,
    update_teacher_assignment_status,
)


router = APIRouter(
    prefix="/teacher-assignments",
    tags=["Teacher Assignments"]
)


# =====================================================
# HELPER: SCHOOL ADMIN AUTHORIZATION
# =====================================================

def verify_school_admin(current_user: User):

    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can manage teacher assignments."
        )

    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not linked to a school."
        )


# =====================================================
# 1. CREATE TEACHER ASSIGNMENT
# =====================================================

@router.post(
    "",
    response_model=TeacherAssignmentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_teacher_assignment_endpoint(
    assignment_data: TeacherAssignmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        assignment = create_teacher_assignment(
            db=db,
            school_id=current_user.school_id,
            assignment_data=assignment_data
        )

        return assignment

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


# =====================================================
# 2. GET ALL TEACHER ASSIGNMENTS
# =====================================================

@router.get(
    "",
    response_model=list[TeacherAssignmentResponse]
)
def list_teacher_assignments_endpoint(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    assignments = get_teacher_assignments(
        db=db,
        school_id=current_user.school_id
    )

    return assignments


# =====================================================
# 3. GET TEACHER ASSIGNMENT BY ID
# =====================================================

@router.get(
    "/{assignment_id}",
    response_model=TeacherAssignmentResponse
)
def get_teacher_assignment_endpoint(
    assignment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        assignment = get_teacher_assignment_by_id(
            db=db,
            assignment_id=assignment_id,
            school_id=current_user.school_id
        )

        return assignment

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


# =====================================================
# 4. GET ASSIGNMENTS BY TEACHER
# =====================================================

@router.get(
    "/teacher/{teacher_id}",
    response_model=list[TeacherAssignmentResponse]
)
def get_teacher_assignments_by_teacher_endpoint(
    teacher_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    assignments = get_teacher_assignments_by_teacher(
        db=db,
        teacher_id=teacher_id,
        school_id=current_user.school_id
    )

    return assignments


# =====================================================
# 5. UPDATE TEACHER ASSIGNMENT
# =====================================================

@router.put(
    "/{assignment_id}",
    response_model=TeacherAssignmentResponse
)
def update_teacher_assignment_endpoint(
    assignment_id: int,
    assignment_data: TeacherAssignmentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        assignment = update_teacher_assignment(
            db=db,
            assignment_id=assignment_id,
            school_id=current_user.school_id,
            assignment_data=assignment_data
        )

        return assignment

    except ValueError as error:
        error_message = str(error)

        if error_message == "Teacher assignment not found.":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_message
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )


# =====================================================
# 6. UPDATE ASSIGNMENT STATUS
# =====================================================

@router.patch(
    "/{assignment_id}/status",
    response_model=TeacherAssignmentResponse
)
def update_teacher_assignment_status_endpoint(
    assignment_id: int,
    status_data: TeacherAssignmentStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_school_admin(current_user)

    try:
        assignment = update_teacher_assignment_status(
            db=db,
            assignment_id=assignment_id,
            school_id=current_user.school_id,
            status_data=status_data
        )

        return assignment

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )