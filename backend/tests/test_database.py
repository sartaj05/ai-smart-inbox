from datetime import datetime, timezone

from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import Session

from app.db.base import Base
from app.db.models import MessageRecord


def build_test_engine():
    return create_engine("sqlite:///:memory:")


def test_messages_table_has_expected_schema() -> None:
    engine = build_test_engine()
    Base.metadata.create_all(engine)

    inspector = inspect(engine)
    columns = {column["name"] for column in inspector.get_columns("messages")}
    constraints = {constraint["name"] for constraint in inspector.get_check_constraints("messages")}

    assert "messages" in inspector.get_table_names()
    assert {"id", "content", "priority", "priority_score", "created_at"}.issubset(columns)
    assert "ck_messages_priority" in constraints
    assert "ck_messages_priority_score" in constraints


def test_message_record_persists_with_database_defaults() -> None:
    engine = build_test_engine()
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        session.add(
            MessageRecord(
                id="message_db_001",
                platform="telegram",
                sender_id="contact_001",
                sender_name="Database Test",
                content="Persist this message.",
                source_type="authorized_history",
                priority="normal",
                priority_score=50,
                created_at=datetime.now(timezone.utc),
            )
        )
        session.commit()

        saved_message = session.get(MessageRecord, "message_db_001")

    assert saved_message is not None
    assert saved_message.is_vip is False
    assert saved_message.reply_status == "pending"
    assert saved_message.original_read_status == "unknown"
