"""linked_accounts

Revision ID: 0003
Revises: 0002
Create Date: 2026-12-14
"""
import sqlalchemy as sa

from alembic import op

revision = "0003"
down_revision = "0002"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "linked_accounts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("account_email", sa.String(), nullable=False),
        sa.Column("access_token_enc", sa.String(), nullable=True),
        sa.Column("refresh_token_enc", sa.String(), nullable=True),
        sa.Column("token_expires_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("is_active", sa.Boolean(), server_default=sa.true(), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
        sa.UniqueConstraint("user_id", "account_email", name="uq_linked_accounts_user_email"),
    )
    op.create_foreign_key(
        "fk_emails_linked_account_id", "emails", "linked_accounts", ["linked_account_id"], ["id"]
    )


def downgrade() -> None:
    op.drop_constraint("fk_emails_linked_account_id", "emails", type_="foreignkey")
    op.drop_table("linked_accounts")
