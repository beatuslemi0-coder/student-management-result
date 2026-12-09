from logging.config import fileConfig

from sqlalchemy import create_engine
from sqlalchemy import pool

from alembic import context

# Import database Base
from app.db.database import Base

# Import application settings
from app.core.config import settings
from app.models import School, SchoolType, SchoolStatus, User, UserRole, ParentStudent


# Alembic configuration
config = context.config


# Configure logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# Database URL kutoka kwenye settings
DATABASE_URL = settings.DATABASE_URL


# SQLAlchemy metadata
target_metadata = Base.metadata


# Offline migrations
def run_migrations_offline() -> None:

    context.configure(
        url=DATABASE_URL,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


# Online migrations
def run_migrations_online() -> None:

    # Kutengeneza database engine
    connectable = create_engine(
        DATABASE_URL,
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:

        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()

    connectable.dispose()


# Run migrations
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()