from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.core.config import settings


# Kuunganisha application na PostgreSQL
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True
)


# Kutengeneza database session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Base class kwa database models
class Base(DeclarativeBase):
    pass


# Dependency ya kupata database session
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()