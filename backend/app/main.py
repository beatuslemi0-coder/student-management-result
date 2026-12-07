from fastapi import FastAPI

from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.super_admin import router as super_admin_router
from app.api.v1.endpoints.school_admin import router as school_admin_router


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