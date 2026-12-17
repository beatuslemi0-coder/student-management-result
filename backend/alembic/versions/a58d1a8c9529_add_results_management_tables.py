"""add results management tables

Revision ID: a58d1a8c9529
Revises: 93c63dc76d4a
Create Date: 2026-12-13 16:47:34.656658

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# Shared PostgreSQL ENUM kwa PRIMARY na SECONDARY
education_level_enum = sa.Enum(
    'PRIMARY',
    'SECONDARY',
    name='education_level_enum',
    create_type=False
)


# revision identifiers, used by Alembic.
revision: str = 'a58d1a8c9529'
down_revision: Union[str, Sequence[str], None] = '93c63dc76d4a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    # Unda shared ENUM kabla ya kuunda tables
    education_level_enum.create(op.get_bind(), checkfirst=True)

    # ==========================================
    # 1. ACADEMIC YEARS
    # ==========================================

    op.create_table(
        'academic_years',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('school_id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=20), nullable=False),
        sa.Column('start_date', sa.Date(), nullable=False),
        sa.Column('end_date', sa.Date(), nullable=False),
        sa.Column(
            'status',
            sa.Enum(
                'UPCOMING',
                'ACTIVE',
                'COMPLETED',
                name='academic_year_status_enum'
            ),
            nullable=False
        ),
        sa.Column(
            'created_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.Column(
            'updated_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.CheckConstraint(
            'end_date >= start_date',
            name='ck_academic_year_valid_dates'
        ),
        sa.ForeignKeyConstraint(
            ['school_id'],
            ['schools.id'],
            ondelete='CASCADE'
        ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint(
            'school_id',
            'name',
            name='uq_academic_year_school_name'
        )
    )

    op.create_index(
        op.f('ix_academic_years_id'),
        'academic_years',
        ['id'],
        unique=False
    )

    op.create_index(
        op.f('ix_academic_years_school_id'),
        'academic_years',
        ['school_id'],
        unique=False
    )

    # ==========================================
    # 2. GRADING SCALES
    # ==========================================

    op.create_table(
        'grading_scales',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('school_id', sa.Integer(), nullable=False),
        sa.Column(
            'education_level',
            education_level_enum,
            nullable=False
        ),
        sa.Column('grade', sa.String(length=10), nullable=False),
        sa.Column(
            'minimum_percentage',
            sa.Numeric(precision=5, scale=2),
            nullable=False
        ),
        sa.Column(
            'maximum_percentage',
            sa.Numeric(precision=5, scale=2),
            nullable=False
        ),
        sa.Column(
            'points',
            sa.Numeric(precision=5, scale=2),
            nullable=True
        ),
        sa.Column('remarks', sa.String(length=150), nullable=True),
        sa.Column(
            'created_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.Column(
            'updated_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.CheckConstraint(
            'minimum_percentage <= maximum_percentage',
            name='ck_grading_min_max'
        ),
        sa.CheckConstraint(
            'minimum_percentage >= 0 AND maximum_percentage <= 100',
            name='ck_grading_percentage_range'
        ),
        sa.ForeignKeyConstraint(
            ['school_id'],
            ['schools.id'],
            ondelete='CASCADE'
        ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint(
            'school_id',
            'education_level',
            'grade',
            name='uq_grading_scale_school_level_grade'
        )
    )

    op.create_index(
        op.f('ix_grading_scales_id'),
        'grading_scales',
        ['id'],
        unique=False
    )

    op.create_index(
        op.f('ix_grading_scales_school_id'),
        'grading_scales',
        ['school_id'],
        unique=False
    )

    # ==========================================
    # 3. SCHOOL CLASSES
    # ==========================================

    op.create_table(
        'school_classes',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('school_id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column(
            'education_level',
            education_level_enum,
            nullable=False
        ),
        sa.Column(
            'created_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.Column(
            'updated_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.ForeignKeyConstraint(
            ['school_id'],
            ['schools.id'],
            ondelete='CASCADE'
        ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint(
            'school_id',
            'name',
            'education_level',
            name='uq_school_class_name_level'
        )
    )

    op.create_index(
        op.f('ix_school_classes_id'),
        'school_classes',
        ['id'],
        unique=False
    )

    op.create_index(
        op.f('ix_school_classes_school_id'),
        'school_classes',
        ['school_id'],
        unique=False
    )

    # ==========================================
    # 4. SUBJECTS
    # ==========================================

    op.create_table(
        'subjects',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('school_id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=150), nullable=False),
        sa.Column('code', sa.String(length=30), nullable=False),
        sa.Column(
            'education_level',
            education_level_enum,
            nullable=False
        ),
        sa.Column(
            'created_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.Column(
            'updated_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.ForeignKeyConstraint(
            ['school_id'],
            ['schools.id'],
            ondelete='CASCADE'
        ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint(
            'school_id',
            'code',
            'education_level',
            name='uq_subject_school_code_level'
        )
    )

    op.create_index(
        op.f('ix_subjects_id'),
        'subjects',
        ['id'],
        unique=False
    )

    op.create_index(
        op.f('ix_subjects_school_id'),
        'subjects',
        ['school_id'],
        unique=False
    )

    # ==========================================
    # 5. EXAMS
    # ==========================================

    op.create_table(
        'exams',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('school_id', sa.Integer(), nullable=False),
        sa.Column('class_id', sa.Integer(), nullable=False),
        sa.Column('academic_year_id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=150), nullable=False),
        sa.Column(
            'exam_type',
            sa.Enum(
                'WEEKLY_TEST',
                'MONTHLY_TEST',
                'MIDTERM',
                'TERMINAL',
                'ANNUAL',
                'MOCK',
                name='exam_type_enum'
            ),
            nullable=False
        ),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('start_date', sa.Date(), nullable=False),
        sa.Column('end_date', sa.Date(), nullable=False),
        sa.Column(
            'status',
            sa.Enum(
                'DRAFT',
                'ONGOING',
                'COMPLETED',
                'PUBLISHED',
                name='exam_status_enum'
            ),
            nullable=False
        ),
        sa.Column(
            'created_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.Column(
            'updated_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.CheckConstraint(
            'end_date >= start_date',
            name='ck_exam_valid_dates'
        ),
        sa.ForeignKeyConstraint(
            ['academic_year_id'],
            ['academic_years.id'],
            ondelete='RESTRICT'
        ),
        sa.ForeignKeyConstraint(
            ['class_id'],
            ['school_classes.id'],
            ondelete='RESTRICT'
        ),
        sa.ForeignKeyConstraint(
            ['school_id'],
            ['schools.id'],
            ondelete='CASCADE'
        ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint(
            'school_id',
            'class_id',
            'academic_year_id',
            'name',
            name='uq_exam_school_class_year_name'
        )
    )

    op.create_index(
        op.f('ix_exams_academic_year_id'),
        'exams',
        ['academic_year_id'],
        unique=False
    )

    op.create_index(
        op.f('ix_exams_class_id'),
        'exams',
        ['class_id'],
        unique=False
    )

    op.create_index(
        op.f('ix_exams_id'),
        'exams',
        ['id'],
        unique=False
    )

    op.create_index(
        op.f('ix_exams_school_id'),
        'exams',
        ['school_id'],
        unique=False
    )

    # ==========================================
    # 6. STUDENT ENROLLMENTS
    # ==========================================

    op.create_table(
        'student_enrollments',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('school_id', sa.Integer(), nullable=False),
        sa.Column('student_id', sa.Integer(), nullable=False),
        sa.Column('class_id', sa.Integer(), nullable=False),
        sa.Column('academic_year_id', sa.Integer(), nullable=False),
        sa.Column(
            'status',
            sa.Enum(
                'ACTIVE',
                'COMPLETED',
                'TRANSFERRED',
                name='enrollment_status_enum'
            ),
            nullable=False
        ),
        sa.Column(
            'enrolled_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.Column(
            'created_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.Column(
            'updated_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.ForeignKeyConstraint(
            ['academic_year_id'],
            ['academic_years.id'],
            ondelete='RESTRICT'
        ),
        sa.ForeignKeyConstraint(
            ['class_id'],
            ['school_classes.id'],
            ondelete='RESTRICT'
        ),
        sa.ForeignKeyConstraint(
            ['school_id'],
            ['schools.id'],
            ondelete='CASCADE'
        ),
        sa.ForeignKeyConstraint(
            ['student_id'],
            ['users.id'],
            ondelete='CASCADE'
        ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint(
            'school_id',
            'student_id',
            'academic_year_id',
            name='uq_student_school_academic_year'
        )
    )

    op.create_index(
        op.f('ix_student_enrollments_academic_year_id'),
        'student_enrollments',
        ['academic_year_id'],
        unique=False
    )

    op.create_index(
        op.f('ix_student_enrollments_class_id'),
        'student_enrollments',
        ['class_id'],
        unique=False
    )

    op.create_index(
        op.f('ix_student_enrollments_id'),
        'student_enrollments',
        ['id'],
        unique=False
    )

    op.create_index(
        op.f('ix_student_enrollments_school_id'),
        'student_enrollments',
        ['school_id'],
        unique=False
    )

    op.create_index(
        op.f('ix_student_enrollments_student_id'),
        'student_enrollments',
        ['student_id'],
        unique=False
    )

    # ==========================================
    # 7. EXAM SUBJECTS
    # ==========================================

    op.create_table(
        'exam_subjects',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('exam_id', sa.Integer(), nullable=False),
        sa.Column('subject_id', sa.Integer(), nullable=False),
        sa.Column(
            'maximum_marks',
            sa.Numeric(precision=7, scale=2),
            nullable=False
        ),
        sa.Column(
            'created_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.CheckConstraint(
            'maximum_marks > 0',
            name='ck_exam_subject_maximum_marks_positive'
        ),
        sa.ForeignKeyConstraint(
            ['exam_id'],
            ['exams.id'],
            ondelete='CASCADE'
        ),
        sa.ForeignKeyConstraint(
            ['subject_id'],
            ['subjects.id'],
            ondelete='RESTRICT'
        ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint(
            'exam_id',
            'subject_id',
            name='uq_exam_subject'
        )
    )

    op.create_index(
        op.f('ix_exam_subjects_exam_id'),
        'exam_subjects',
        ['exam_id'],
        unique=False
    )

    op.create_index(
        op.f('ix_exam_subjects_id'),
        'exam_subjects',
        ['id'],
        unique=False
    )

    op.create_index(
        op.f('ix_exam_subjects_subject_id'),
        'exam_subjects',
        ['subject_id'],
        unique=False
    )

    # ==========================================
    # 8. RESULT PUBLICATIONS
    # ==========================================

    op.create_table(
        'result_publications',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('school_id', sa.Integer(), nullable=False),
        sa.Column('exam_id', sa.Integer(), nullable=False),
        sa.Column('published_by', sa.Integer(), nullable=False),
        sa.Column(
            'published_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.ForeignKeyConstraint(
            ['exam_id'],
            ['exams.id'],
            ondelete='CASCADE'
        ),
        sa.ForeignKeyConstraint(
            ['published_by'],
            ['users.id'],
            ondelete='RESTRICT'
        ),
        sa.ForeignKeyConstraint(
            ['school_id'],
            ['schools.id'],
            ondelete='CASCADE'
        ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint(
            'exam_id',
            name='uq_result_publication_exam'
        )
    )

    op.create_index(
        op.f('ix_result_publications_exam_id'),
        'result_publications',
        ['exam_id'],
        unique=False
    )

    op.create_index(
        op.f('ix_result_publications_id'),
        'result_publications',
        ['id'],
        unique=False
    )

    op.create_index(
        op.f('ix_result_publications_school_id'),
        'result_publications',
        ['school_id'],
        unique=False
    )

    # ==========================================
    # 9. STUDENT RESULTS
    # ==========================================

    op.create_table(
        'student_results',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('school_id', sa.Integer(), nullable=False),
        sa.Column('exam_subject_id', sa.Integer(), nullable=False),
        sa.Column('student_enrollment_id', sa.Integer(), nullable=False),
        sa.Column(
            'marks_obtained',
            sa.Numeric(precision=7, scale=2),
            nullable=False
        ),
        sa.Column('remarks', sa.Text(), nullable=True),
        sa.Column(
            'status',
            sa.Enum(
                'DRAFT',
                'SUBMITTED',
                'APPROVED',
                'REJECTED',
                name='result_status_enum'
            ),
            nullable=False
        ),
        sa.Column('entered_by', sa.Integer(), nullable=False),
        sa.Column('reviewed_by', sa.Integer(), nullable=True),
        sa.Column('reviewed_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            'created_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.Column(
            'updated_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False
        ),
        sa.CheckConstraint(
            'marks_obtained >= 0',
            name='ck_student_result_marks_non_negative'
        ),
        sa.ForeignKeyConstraint(
            ['entered_by'],
            ['users.id'],
            ondelete='RESTRICT'
        ),
        sa.ForeignKeyConstraint(
            ['exam_subject_id'],
            ['exam_subjects.id'],
            ondelete='CASCADE'
        ),
        sa.ForeignKeyConstraint(
            ['reviewed_by'],
            ['users.id'],
            ondelete='SET NULL'
        ),
        sa.ForeignKeyConstraint(
            ['school_id'],
            ['schools.id'],
            ondelete='CASCADE'
        ),
        sa.ForeignKeyConstraint(
            ['student_enrollment_id'],
            ['student_enrollments.id'],
            ondelete='CASCADE'
        ),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint(
            'exam_subject_id',
            'student_enrollment_id',
            name='uq_student_result_exam_enrollment'
        )
    )

    op.create_index(
        op.f('ix_student_results_exam_subject_id'),
        'student_results',
        ['exam_subject_id'],
        unique=False
    )

    op.create_index(
        op.f('ix_student_results_id'),
        'student_results',
        ['id'],
        unique=False
    )

    op.create_index(
        op.f('ix_student_results_school_id'),
        'student_results',
        ['school_id'],
        unique=False
    )

    op.create_index(
        op.f('ix_student_results_student_enrollment_id'),
        'student_results',
        ['student_enrollment_id'],
        unique=False
    )


def downgrade() -> None:
    """Downgrade schema."""

    # 1. Student Results
    op.drop_index(
        op.f('ix_student_results_student_enrollment_id'),
        table_name='student_results'
    )
    op.drop_index(
        op.f('ix_student_results_school_id'),
        table_name='student_results'
    )
    op.drop_index(
        op.f('ix_student_results_id'),
        table_name='student_results'
    )
    op.drop_index(
        op.f('ix_student_results_exam_subject_id'),
        table_name='student_results'
    )
    op.drop_table('student_results')

    # 2. Result Publications
    op.drop_index(
        op.f('ix_result_publications_school_id'),
        table_name='result_publications'
    )
    op.drop_index(
        op.f('ix_result_publications_id'),
        table_name='result_publications'
    )
    op.drop_index(
        op.f('ix_result_publications_exam_id'),
        table_name='result_publications'
    )
    op.drop_table('result_publications')

    # 3. Exam Subjects
    op.drop_index(
        op.f('ix_exam_subjects_subject_id'),
        table_name='exam_subjects'
    )
    op.drop_index(
        op.f('ix_exam_subjects_id'),
        table_name='exam_subjects'
    )
    op.drop_index(
        op.f('ix_exam_subjects_exam_id'),
        table_name='exam_subjects'
    )
    op.drop_table('exam_subjects')

    # 4. Student Enrollments
    op.drop_index(
        op.f('ix_student_enrollments_student_id'),
        table_name='student_enrollments'
    )
    op.drop_index(
        op.f('ix_student_enrollments_school_id'),
        table_name='student_enrollments'
    )
    op.drop_index(
        op.f('ix_student_enrollments_id'),
        table_name='student_enrollments'
    )
    op.drop_index(
        op.f('ix_student_enrollments_class_id'),
        table_name='student_enrollments'
    )
    op.drop_index(
        op.f('ix_student_enrollments_academic_year_id'),
        table_name='student_enrollments'
    )
    op.drop_table('student_enrollments')

    # 5. Exams
    op.drop_index(
        op.f('ix_exams_school_id'),
        table_name='exams'
    )
    op.drop_index(
        op.f('ix_exams_id'),
        table_name='exams'
    )
    op.drop_index(
        op.f('ix_exams_class_id'),
        table_name='exams'
    )
    op.drop_index(
        op.f('ix_exams_academic_year_id'),
        table_name='exams'
    )
    op.drop_table('exams')

    # 6. Subjects
    op.drop_index(
        op.f('ix_subjects_school_id'),
        table_name='subjects'
    )
    op.drop_index(
        op.f('ix_subjects_id'),
        table_name='subjects'
    )
    op.drop_table('subjects')

    # 7. School Classes
    op.drop_index(
        op.f('ix_school_classes_school_id'),
        table_name='school_classes'
    )
    op.drop_index(
        op.f('ix_school_classes_id'),
        table_name='school_classes'
    )
    op.drop_table('school_classes')

    # 8. Grading Scales
    op.drop_index(
        op.f('ix_grading_scales_school_id'),
        table_name='grading_scales'
    )
    op.drop_index(
        op.f('ix_grading_scales_id'),
        table_name='grading_scales'
    )
    op.drop_table('grading_scales')

    # 9. Academic Years
    op.drop_index(
        op.f('ix_academic_years_school_id'),
        table_name='academic_years'
    )
    op.drop_index(
        op.f('ix_academic_years_id'),
        table_name='academic_years'
    )
    op.drop_table('academic_years')

    # Futa shared ENUM baada ya kufuta tables zote
    education_level_enum.drop(op.get_bind(), checkfirst=True)