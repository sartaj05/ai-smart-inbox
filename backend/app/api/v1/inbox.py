from fastapi import APIRouter, HTTPException, Query

from app.models.message import (
    Message,
    MessageListResponse,
    MessagePriority,
    Platform,
)
from app.services.inbox_service import get_message, list_messages

router = APIRouter(prefix="/inbox", tags=["inbox"])


@router.get("/messages", response_model=MessageListResponse)
async def inbox_messages(
    priority: MessagePriority | None = None,
    platform: Platform | None = None,
    search: str | None = Query(default=None, max_length=100),
    limit: int = Query(default=50, ge=1, le=100),
) -> MessageListResponse:
    items = list_messages(priority=priority, platform=platform, search=search, limit=limit)
    return MessageListResponse(items=items, total=len(items))


@router.get("/messages/{message_id}", response_model=Message)
async def inbox_message(message_id: str) -> Message:
    message = get_message(message_id)
    if message is None:
        raise HTTPException(status_code=404, detail="Message not found")
    return message
