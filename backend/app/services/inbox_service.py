from datetime import datetime, timezone

from app.models.message import (
    Message,
    MessagePriority,
    Platform,
)

SAMPLE_MESSAGES: tuple[Message, ...] = (
    Message(
        id="message_001",
        platform=Platform.WHATSAPP,
        sender_id="contact_family_001",
        sender_name="Maya Sharma",
        content="Can we discuss the project today? I have a deadline at 4 PM.",
        source_type="notification_preview",
        priority=MessagePriority.HIGH,
        priority_score=88,
        is_vip=True,
        created_at=datetime(2027, 1, 1, 10, 0, tzinfo=timezone.utc),
    ),
    Message(
        id="message_002",
        platform=Platform.TELEGRAM,
        sender_id="contact_team_002",
        sender_name="Product Team",
        content="The design review is scheduled for tomorrow morning.",
        source_type="authorized_history",
        priority=MessagePriority.NORMAL,
        priority_score=56,
        created_at=datetime(2027, 1, 1, 9, 30, tzinfo=timezone.utc),
    ),
    Message(
        id="message_003",
        platform=Platform.INSTAGRAM,
        sender_id="contact_store_003",
        sender_name="Daily Store",
        content="20% off today only. Tap to see the new collection.",
        source_type="notification_preview",
        priority=MessagePriority.PROMOTIONAL,
        priority_score=12,
        reply_status="not_required",
        created_at=datetime(2027, 1, 1, 8, 15, tzinfo=timezone.utc),
    ),
)


def list_messages(
    *,
    priority: MessagePriority | None = None,
    platform: Platform | None = None,
    search: str | None = None,
    limit: int = 50,
) -> list[Message]:
    normalized_search = search.strip().lower() if search else None
    messages = [
        message
        for message in SAMPLE_MESSAGES
        if (priority is None or message.priority == priority)
        and (platform is None or message.platform == platform)
        and (
            normalized_search is None
            or normalized_search in message.content.lower()
            or normalized_search in message.sender_name.lower()
        )
    ]
    return messages[:limit]


def get_message(message_id: str) -> Message | None:
    return next((message for message in SAMPLE_MESSAGES if message.id == message_id), None)
