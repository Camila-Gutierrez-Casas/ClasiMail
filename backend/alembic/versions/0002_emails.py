"""emails

Revision ID: 0002
Revises: 0001
Create Date: 2026-12-13
"""
import sqlalchemy as sa

from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "emails",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("owner_user_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("linked_account_id", sa.Integer(), nullable=True),
        sa.Column("graph_message_id", sa.String(), nullable=True),
        sa.Column("subject", sa.String(), nullable=False),
        sa.Column("body", sa.String(), nullable=False),
        sa.Column("body_preview", sa.String(), nullable=True),
        sa.Column("sender", sa.String(), nullable=True),
        sa.Column("source_account", sa.String(), nullable=True),
        sa.Column("has_attachments", sa.Boolean(), server_default=sa.false(), nullable=False),
        sa.Column("original_category", sa.String(), nullable=False),
        sa.Column("predicted_category", sa.String(), nullable=False),
        sa.Column("confidence", sa.Float(), nullable=False),
        sa.Column("was_corrected", sa.Boolean(), server_default=sa.false(), nullable=False),
        sa.Column("is_synced_from_microsoft", sa.Boolean(), nullable=False),
        sa.Column("received_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
        sa.UniqueConstraint(
            "linked_account_id", "graph_message_id", name="uq_emails_account_message"
        ),
    )
    op.create_index("ix_emails_owner_category", "emails", ["owner_user_id", "predicted_category"])
    op.create_index("ix_emails_owner_received", "emails", ["owner_user_id", "received_at"])


def downgrade() -> None:
    op.drop_table("emails")
