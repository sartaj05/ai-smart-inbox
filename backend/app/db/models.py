from datetime import datetime

from sqlalchemy import Boolean, CheckConstraint, DateTime, Integer, String, Text, false, text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class MessageRecord(Base):
    __tablename__ = "messages"
    __table_args__ = (
        CheckConstraint(
            "platform IN ('whatsapp', 'instagram', 'telegram')",
            name="ck_messages_platform",
        ),
        CheckConstraint(
            "source_type IN ('notification_preview', 'authorized_history')",
            name="ck_messages_source_type",
        ),
        CheckConstraint(
            "priority IN ('critical', 'high', 'normal', 'low', 'promotional')",
            name="ck_messages_priority",
        ),
        CheckConstraint(
            "reply_status IN ('not_required', 'pending', 'completed')",
            name="ck_messages_reply_status",
        ),
        CheckConstraint(
            "original_read_status IN ('unknown', 'unread', 'read')",
            name="ck_messages_original_read_status",
        ),
        CheckConstraint(
            "priority_score BETWEEN 0 AND 100",
            name="ck_messages_priority_score",
        ),
    )

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    platform: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    sender_id: Mapped[str] = mapped_column(String(255), nullable=False)
    sender_name: Mapped[str] = mapped_column(String(255), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    source_type: Mapped[str] = mapped_column(String(32), nullable=False)
    priority: Mapped[str] = mapped_column(String(16), nullable=False, index=True)
    priority_score: Mapped[int] = mapped_column(Integer, nullable=False)
    is_vip: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default=false()
    )
    reply_status: Mapped[str] = mapped_column(
        String(16), nullable=False, default="pending", server_default=text("'pending'")
    )
    original_read_status: Mapped[str] = mapped_column(
        String(16), nullable=False, default="unknown", server_default=text("'unknown'")
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, index=True
    )
