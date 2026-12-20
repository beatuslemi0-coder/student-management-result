from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User, UserRole
from app.models.student_result import StudentResult
from app.core.dependencies import get_current_user,get_current_head_teacher

from app.schemas.student_result import (
    StudentResultCreate,
    StudentResultUpdate,
    StudentResultResponse,
)

from app.services.results_service import (
    create_student_result,
    get_student_result_by_id,
    update_student_result,
    submit_student_result,
    approve_student_result,
    reject_student_result,
)


router = APIRouter(
    prefix="/student-results",
    tags=["Student Results"]
)


# =====================================================
# HELPER: TEACHER AUTHORIZATION
# =====================================================

def verify_teacher(current_user: User):

    if current_user.role != UserRole.TEACHER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only TEACHER can manage student results."
        )

    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Teacher is not linked to a school."
        )


# =====================================================
# 1. ENTER STUDENT RESULT
# =====================================================

@router.post(
    "",
    response_model=StudentResultResponse,
    status_code=status.HTTP_201_CREATED
)
def create_student_result_endpoint(
    result_data: StudentResultCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_teacher(current_user)

    try:
        result = create_student_result(
            db=db,
            school_id=current_user.school_id,
            entered_by=current_user.id,
            result_data=result_data
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


# =====================================================
# 2. GET RESULTS ENTERED BY CURRENT TEACHER
# =====================================================

@router.get(
    "",
    response_model=list[StudentResultResponse]
)
def list_student_results_endpoint(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_teacher(current_user)

    results = db.query(StudentResult).filter(
        StudentResult.school_id == current_user.school_id,
        StudentResult.entered_by == current_user.id
    ).order_by(
        StudentResult.id.desc()
    ).all()

    return results


# =====================================================
# 3. GET STUDENT RESULT BY ID
# =====================================================

@router.get(
    "/{result_id}",
    response_model=StudentResultResponse
)
def get_student_result_endpoint(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_teacher(current_user)

    try:
        result = get_student_result_by_id(
            db=db,
            result_id=result_id,
            school_id=current_user.school_id
        )

        # Hakikisha matokeo yameingizwa na mwalimu huyu
        if result.entered_by != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You cannot access results entered by another teacher."
            )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


# =====================================================
# 4. UPDATE STUDENT RESULT
# =====================================================

@router.put(
    "/{result_id}",
    response_model=StudentResultResponse
)
def update_student_result_endpoint(
    result_id: int,
    result_data: StudentResultUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_teacher(current_user)

    try:
        result = get_student_result_by_id(
            db=db,
            result_id=result_id,
            school_id=current_user.school_id
        )

        # Hakikisha matokeo yameingizwa na mwalimu huyu
        if result.entered_by != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You cannot update results entered by another teacher."
            )

        updated_result = update_student_result(
            db=db,
            result_id=result_id,
            school_id=current_user.school_id,
            result_data=result_data
        )

        return updated_result

    except ValueError as error:

        error_message = str(error)

        if error_message == "Student result not found.":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_message
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )
        
# =====================================================
# 5. SUBMIT STUDENT RESULT
# =====================================================

@router.post(
    "/{result_id}/submit",
    response_model=StudentResultResponse
)
def submit_student_result_endpoint(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    verify_teacher(current_user)

    try:
        result = submit_student_result(
            db=db,
            result_id=result_id,
            school_id=current_user.school_id,
            teacher_id=current_user.id
        )

        return result

    except ValueError as error:

        error_message = str(error)

        if error_message == "Student result not found.":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_message
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )
        
# =====================================================
# 6. GET PENDING RESULTS FOR HEAD TEACHER
# =====================================================

@router.get(
    "/pending/review",
    response_model=list[StudentResultResponse]
)
def get_pending_student_results_endpoint(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_head_teacher)
):

    # Pata matokeo yaliyowasilishwa katika shule ya Head Teacher
    results = db.query(StudentResult).filter(
        StudentResult.school_id == current_user.school_id,
        StudentResult.status == "SUBMITTED"
    ).order_by(
        StudentResult.id.desc()
    ).all()

    return results

# =====================================================
# 7. APPROVE INDIVIDUAL STUDENT RESULT
# =====================================================

@router.post(
    "/{result_id}/approve",
    response_model=StudentResultResponse
)
def approve_student_result_endpoint(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_head_teacher)
):

    try:
        result = approve_student_result(
            db=db,
            result_id=result_id,
            school_id=current_user.school_id,
            head_teacher_id=current_user.id
        )

        return result

    except ValueError as error:

        error_message = str(error)

        if error_message == "Student result not found.":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_message
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )
        
# =====================================================
# 8. REJECT INDIVIDUAL STUDENT RESULT
# =====================================================

@router.post(
    "/{result_id}/reject",
    response_model=StudentResultResponse
)
def reject_student_result_endpoint(
    result_id: int,
    review_comment: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_head_teacher)
):

    try:
        result = reject_student_result(
            db=db,
            result_id=result_id,
            school_id=current_user.school_id,
            head_teacher_id=current_user.id,
            review_comment=review_comment
        )

        return result

    except ValueError as error:

        error_message = str(error)

        if error_message == "Student result not found.":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_message
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )