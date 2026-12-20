from fastapi import FastAPI

from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.super_admin import router as super_admin_router
from app.api.v1.endpoints.school_admin import router as school_admin_router
from app.api.v1.endpoints.parent import router as parent_router
from app.api.v1.endpoints.teacher_assignment import router as teacher_assignment_router
from app.api.v1.endpoints.school_class import router as school_class_router
from app.api.v1.endpoints.subject import router as subject_router
from app.api.v1.endpoints.academic_year import router as academic_year_router
from app.api.v1.endpoints.student_enrollment import router as student_enrollment_router
from app.api.v1.endpoints.exam import router as exam_router
from app.api.v1.endpoints.exam_subject import router as exam_subject_router
from app.api.v1.endpoints.student_result import router as student_result_router

app = FastAPI(
    title="SMRS API",
    description="Student Management and Result System API",
    version="1.0.0"
)


# Authentication Router
app.include_router(
    auth_router,
    prefix="/api/v1"
)

# Super Admin Router
app.include_router(
    super_admin_router,
    prefix="/api/v1"
)

# School Admin Router
app.include_router(
    school_admin_router,
    prefix="/api/v1"
)

# Parent Dashboard Router
app.include_router(
    parent_router,
    prefix="/api/v1"
)

# Teacher Assignment Router
app.include_router(
    teacher_assignment_router,
    prefix="/api/v1"
)

app.include_router(
    school_class_router,
    prefix="/api/v1"
)

# Subject Management Router
app.include_router(
    subject_router,
    prefix="/api/v1"
)

# Academic Year Management Router
app.include_router(
    academic_year_router,
    prefix="/api/v1"
)

app.include_router(student_enrollment_router, prefix="/api/v1")

# Exam Management Router
app.include_router(
    exam_router,
    prefix="/api/v1"
)

# Exam Subject Management Router
app.include_router(exam_subject_router, prefix="/api/v1")

# Student Results Management Router
app.include_router(
    student_result_router,
    prefix="/api/v1"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to SMRS API",
        "status": "Running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }