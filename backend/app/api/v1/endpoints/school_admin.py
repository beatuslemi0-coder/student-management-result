from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User, UserRole
from app.schemas.user import SchoolUserCreate, SchoolUserUpdate, UserResponse, UserStatusUpdate
from app.core.dependencies import get_current_user

from app.services.school_admin_service import create_school_user, get_school_users, get_school_user_by_id, update_school_user, deactivate_school_user, update_school_user_status, reset_school_user_password, link_parent_to_student, get_parent_students, get_student_parents, unlink_parent_student
from app.schemas.parent_student import (
    ParentStudentCreate,
    ParentStudentResponse
)



router = APIRouter(
    prefix="/school-admin",
    tags=["School Admin"]
)


@router.post(
    "/users",
    status_code=status.HTTP_201_CREATED
)
def register_school_user(
    user_data: SchoolUserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # 1. Hakikisha ni SCHOOL_ADMIN
    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can register school users"
        )

    # 2. Hakikisha admin ana shule
    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not linked to a school"
        )

    # 3. Sajili mtumiaji
    try:
        result = create_school_user(
            db=db,
            user_data=user_data,
            school_id=current_user.school_id
        )

        return {
            "message": "User registered successfully",
            "user": UserResponse.model_validate(result["user"]),
            "temporary_password": result["temporary_password"]
        }

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )
        
@router.get("/users", response_model=list[UserResponse])
def list_school_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Hakikisha ni SCHOOL_ADMIN
    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can view school users"
        )

    # Hakikisha admin ameunganishwa na shule
    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not linked to a school"
        )

    # Pata watumiaji wa shule yake pekee
    users = get_school_users(
        db=db,
        school_id=current_user.school_id
    )

    return users

@router.get("/users/{user_id}", response_model=UserResponse)
def get_school_user_details(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Hakikisha ni SCHOOL_ADMIN
    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can view user details"
        )

    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not linked to a school"
        )

    user = get_school_user_by_id(
        db=db,
        user_id=user_id,
        school_id=current_user.school_id
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found in your school"
        )

    return user

@router.put("/users/{user_id}", response_model=UserResponse)
def update_school_user_endpoint(
    user_id: int,
    user_data: SchoolUserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Hakikisha ni SCHOOL_ADMIN
    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can update school users"
        )

    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not linked to a school"
        )

    try:
        updated_user = update_school_user(
            db=db,
            user_id=user_id,
            school_id=current_user.school_id,
            user_data=user_data
        )

        return updated_user

    except ValueError as error:
        error_message = str(error)

        if error_message == "User not found in your school":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_message
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )
        
@router.delete("/users/{user_id}")
def delete_school_user_endpoint(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Hakikisha ni SCHOOL_ADMIN
    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can deactivate school users"
        )

    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not linked to a school"
        )

    try:
        user = deactivate_school_user(
            db=db,
            user_id=user_id,
            school_id=current_user.school_id,
            requester_user_id=current_user.id
        )

        return {
            "message": "User account deactivated successfully",
            "user": UserResponse.model_validate(user)
        }

    except ValueError as error:
        error_message = str(error)

        if error_message == "User not found in your school":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_message
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )
        
@router.patch("/users/{user_id}/status", response_model=dict)
def change_user_status(
    user_id: int,
    status_data: UserStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can change user status"
        )

    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not associated with a school"
        )

    try:
        user = update_school_user_status(
            db=db,
            user_id=user_id,
            school_id=current_user.school_id,
            requester_user_id=current_user.id,
            status_data=status_data
        )

        return {
            "message": "User account status updated successfully",
            "user": UserResponse.model_validate(user)
        }

    except ValueError as error:
        error_message = str(error)

        if error_message == "User not found in your school":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_message
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )
        
@router.post("/users/{user_id}/reset-password")
def reset_school_user_password_endpoint(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Hakikisha ni SCHOOL_ADMIN
    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only SCHOOL_ADMIN can reset user passwords"
        )

    # Hakikisha admin ameunganishwa na shule
    if current_user.school_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not associated with a school"
        )

    try:
        result = reset_school_user_password(
            db=db,
            user_id=user_id,
            school_id=current_user.school_id,
            requester_user_id=current_user.id
        )

        return {
            "message": "Password reset successfully",
            "user_id": result["user"].id,
            "temporary_password": result["temporary_password"],
            "must_change_password": result["user"].must_change_password
        }

    except ValueError as error:
        error_message = str(error)

        if error_message == "User not found in your school":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error_message
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )
    
# PARENT - STUDENT RELATIONSHIP ENDPOINTS

@router.post(
    "/parent-student",
    response_model=ParentStudentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_parent_student_relationship(
    relationship_data: ParentStudentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Hakikisha mtumiaji ni SCHOOL_ADMIN
    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only School Admin can link parents and students"
        )

    if not current_user.school_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not assigned to any school"
        )

    try:
        relationship = link_parent_to_student(
            db=db,
            school_id=current_user.school_id,
            parent_id=relationship_data.parent_id,
            student_id=relationship_data.student_id
        )

        return relationship

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
        
@router.get(
    "/parents/{parent_id}/students",
    response_model=list[UserResponse]
)
def get_parent_children(
    parent_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Hakikisha mtumiaji ni SCHOOL_ADMIN
    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only School Admin can view parent-student relationships"
        )

    if not current_user.school_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not assigned to any school"
        )

    try:
        students = get_parent_students(
            db=db,
            school_id=current_user.school_id,
            parent_id=parent_id
        )

        return students

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
        
@router.get(
    "/students/{student_id}/parents",
    response_model=list[UserResponse]
)
def get_student_guardians(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Hakikisha mtumiaji ni SCHOOL_ADMIN
    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only School Admin can view parent-student relationships"
        )

    if not current_user.school_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not assigned to any school"
        )

    try:
        parents = get_student_parents(
            db=db,
            school_id=current_user.school_id,
            student_id=student_id
        )

        return parents

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
        
@router.delete(
    "/parent-student/{parent_id}/{student_id}"
)
def delete_parent_student_relationship(
    parent_id: int,
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Hakikisha mtumiaji ni SCHOOL_ADMIN
    if current_user.role != UserRole.SCHOOL_ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only School Admin can remove parent-student relationships"
        )

    if not current_user.school_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School Admin is not assigned to any school"
        )

    try:
        unlink_parent_student(
            db=db,
            school_id=current_user.school_id,
            parent_id=parent_id,
            student_id=student_id
        )

        return {
            "message": "Parent-student relationship removed successfully"
        }

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )