"""roles y users

Revision ID: 0001
Revises:
Create Date: 2026-12-10
"""
import sqlalchemy as sa

from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    roles = op.create_table(
        "roles",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(), nullable=False),
        sa.UniqueConstraint("name"),
    )
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("full_name", sa.String(), nullable=False),
        sa.Column("email", sa.String(), nullable=False),
        sa.Column("password_hash", sa.String(), nullable=False),
        sa.Column("role_id", sa.Integer(), sa.ForeignKey("roles.id"), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
        sa.UniqueConstraint("email"),
        sa.CheckConstraint("email = lower(email)", name="ck_users_email_lower"),
    )
    # Datos de referencia fijos: el registro no depende del seed.
    op.bulk_insert(roles, [{"name": n} for n in ("admin", "secretaria", "usuario")])


def downgrade() -> None:
    op.drop_table("users")
    op.drop_table("roles")
