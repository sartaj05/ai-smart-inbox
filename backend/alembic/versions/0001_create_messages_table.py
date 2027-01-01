"""Create messages table.

Revision ID: 0001_create_messages
Revises:
Create Date: 2027-01-01
"""

from typing import Sequence, Union

import sqlalchemy as sa

from alembic import op

revision: str = "0001_create_messages"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "messages",
        sa.Column("id", sa.String(length=64), nullable=False),
        sa.Column("platform", sa.String(length=32), nullable=False),
        sa.Column("sender_id", sa.String(length=255), nullable=False),
        sa.Column("sender_name", sa.String(length=255), nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("source_type", sa.String(length=32), nullable=False),
        sa.Column("priority", sa.String(length=16), nullable=False),
        sa.Column("priority_score", sa.Integer(), nullable=False),
        sa.Column("is_vip", sa.Boolean(), server_default=sa.false(), nullable=False),
        sa.Column(
            "reply_status",
            sa.String(length=16),
            server_default=sa.text("'pending'"),
            nullable=False,
        ),
        sa.Column(
            "original_read_status",
            sa.String(length=16),
            server_default=sa.text("'unknown'"),
            nullable=False,
        ),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint(
            "platform IN ('whatsapp', 'instagram', 'telegram')",
            name="ck_messages_platform",
        ),
        sa.CheckConstraint(
            "source_type IN ('notification_preview', 'authorized_history')",
            name="ck_messages_source_type",
        ),
        sa.CheckConstraint(
            "priority IN ('critical', 'high', 'normal', 'low', 'promotional')",
            name="ck_messages_priority",
        ),
        sa.CheckConstraint(
            "reply_status IN ('not_required', 'pending', 'completed')",
            name="ck_messages_reply_status",
        ),
        sa.CheckConstraint(
            "original_read_status IN ('unknown', 'unread', 'read')",
            name="ck_messages_original_read_status",
        ),
        sa.CheckConstraint(
            "priority_score BETWEEN 0 AND 100",
            name="ck_messages_priority_score",
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_messages_created_at", "messages", ["created_at"], unique=False)
    op.create_index("ix_messages_platform", "messages", ["platform"], unique=False)
    op.create_index("ix_messages_priority", "messages", ["priority"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_messages_priority", table_name="messages")
    op.drop_index("ix_messages_platform", table_name="messages")
    op.drop_index("ix_messages_created_at", table_name="messages")
    op.drop_table("messages")
