from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, Field


class Platform(StrEnum):
    WHATSAPP = "whatsapp"
    INSTAGRAM = "instagram"
    TELEGRAM = "telegram"


class MessagePriority(StrEnum):
    CRITICAL = "critical"
    HIGH = "high"
    NORMAL = "normal"
    LOW = "low"
    PROMOTIONAL = "promotional"


class MessageSource(StrEnum):
    NOTIFICATION_PREVIEW = "notification_preview"
    AUTHORIZED_HISTORY = "authorized_history"


class ReplyStatus(StrEnum):
    NOT_REQUIRED = "not_required"
    PENDING = "pending"
    COMPLETED = "completed"


class OriginalReadStatus(StrEnum):
    UNKNOWN = "unknown"
    UNREAD = "unread"
    READ = "read"


class Message(BaseModel):
    id: str = Field(min_length=1)
    platform: Platform
    sender_id: str = Field(min_length=1)
    sender_name: str = Field(min_length=1)
    content: str = Field(min_length=1)
    source_type: MessageSource
    priority: MessagePriority
    priority_score: int = Field(ge=0, le=100)
    is_vip: bool = False
    reply_status: ReplyStatus = ReplyStatus.PENDING
    original_read_status: OriginalReadStatus = OriginalReadStatus.UNKNOWN
    created_at: datetime


class MessageListResponse(BaseModel):
    items: list[Message]
    total: int
