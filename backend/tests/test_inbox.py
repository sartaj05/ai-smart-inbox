from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_inbox_lists_sample_messages() -> None:
    response = client.get("/api/v1/inbox/messages")

    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 3
    assert body["items"][0]["id"] == "message_001"


def test_inbox_filters_by_priority() -> None:
    response = client.get("/api/v1/inbox/messages", params={"priority": "high"})

    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 1
    assert body["items"][0]["priority"] == "high"


def test_inbox_searches_sender_and_content() -> None:
    response = client.get("/api/v1/inbox/messages", params={"search": "deadline"})

    assert response.status_code == 200
    assert response.json()["items"][0]["id"] == "message_001"


def test_inbox_returns_message_detail() -> None:
    response = client.get("/api/v1/inbox/messages/message_002")

    assert response.status_code == 200
    assert response.json()["sender_name"] == "Product Team"


def test_inbox_returns_not_found_for_unknown_message() -> None:
    response = client.get("/api/v1/inbox/messages/unknown")

    assert response.status_code == 404
