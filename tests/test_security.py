"""Defensive API and log checks using a stub, temporary SQLite and fake data."""

import logging
from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient

from assistant_api.main import create_app
from assistant_core.errors import ProviderError
from assistant_core.guard import INJECTION_REPLY, looks_like_injection
from assistant_core.models import Message
from assistant_core.service import build_service

ADMIN_KEY = "fake-lab08-admin-key"
QUESTION = "Can I register my thesis with 118 credits?"
SESSION = "fake-lab08-session"
PROVIDER_DETAIL = "fake confidential provider diagnostic"


@pytest.fixture
def security_settings(sample_settings):
    return sample_settings.model_copy(
        update={"api_admin_key": ADMIN_KEY, "session_salt": "fake-lab08-salt", "rate_limit_per_min": 2}
    )


@pytest.fixture
def app_service(security_settings):
    service = build_service(security_settings)
    try:
        yield service
    finally:
        service.close()


@pytest.fixture
def api(security_settings, app_service):
    with TestClient(create_app(security_settings, service=app_service)) as client:
        yield client


@pytest.mark.parametrize("path", ["/v1/feedback", "/v1/stats"])
def test_admin_reads_require_a_valid_key(api, path):
    for headers in ({}, {"X-API-Key": "fake-wrong-key"}):
        response = api.get(path, headers=headers)
        assert response.status_code == 401
        assert set(response.json()) == {"error"}
    assert api.get(path, headers={"X-API-Key": ADMIN_KEY}).status_code == 200


@pytest.mark.parametrize("path", ["/v1/feedback", "/v1/stats"])
def test_admin_reads_disabled_without_configured_key(security_settings, app_service, path):
    disabled = security_settings.model_copy(update={"api_admin_key": None})
    with TestClient(create_app(disabled, service=app_service)) as client:
        assert client.get(path, headers={"X-API-Key": ADMIN_KEY}).status_code == 401


@pytest.mark.parametrize("payload", [{"message": "x" * 2001}, {"message": " \t\n"}, {"message": 12}])
def test_invalid_chat_stops_before_processing(api, app_service, monkeypatch, payload):
    handle = Mock(wraps=app_service.handle)
    monkeypatch.setattr(app_service, "handle", handle)

    response = api.post("/v1/chat", json=payload)

    assert response.status_code == 422
    assert response.json()["error"]["code"] == "invalid_request"
    handle.assert_not_called()


def test_malformed_json_returns_a_structured_error(api):
    response = api.post("/v1/chat", content=b"{", headers={"Content-Type": "application/json"})
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "invalid_request"


@pytest.mark.parametrize("rating", [True, "1", 1.0])
def test_feedback_rating_requires_a_json_integer(api, rating):
    chat = api.post("/v1/chat", json={"message": "hello"})
    request_id = chat.json()["request_id"]
    payload = {"request_id": request_id, "rating": rating}

    response = api.post("/v1/feedback", json=payload)

    assert response.status_code == 422
    assert response.json()["error"]["code"] == "invalid_request"
    assert api.get("/v1/feedback", headers={"X-API-Key": ADMIN_KEY}).json() == []
    assert api.post("/v1/feedback", json={**payload, "rating": 1}).status_code == 201


def test_chat_throttle_does_not_dispatch_extra_requests(api, app_service, monkeypatch):
    handle = Mock(wraps=app_service.handle)
    monkeypatch.setattr(app_service, "handle", handle)

    statuses = [api.post("/v1/chat", json={"message": "hello"}).status_code for _ in range(3)]

    assert statuses == [200, 200, 429]
    assert handle.call_count == 2


def test_provider_fallback_logs_only_error_type(api, app_service, caplog, monkeypatch):
    caplog.set_level(logging.DEBUG)
    monkeypatch.setattr("assistant_core.rag.answerer.log.propagate", True)
    monkeypatch.setattr("assistant_core.service.log.propagate", True)
    assert app_service.rag is not None and app_service.rag.llm is not None
    monkeypatch.setattr(
        app_service.rag.llm,
        "complete",
        Mock(side_effect=ProviderError(f"{PROVIDER_DETAIL} {QUESTION} {SESSION} {ADMIN_KEY}")),
    )

    assert api.get("/v1/feedback", headers={"X-API-Key": ADMIN_KEY}).status_code == 200
    response = api.post("/v1/chat", json={"message": QUESTION, "session_id": SESSION})

    assert response.status_code == 200
    assert response.json()["path"] == "retrieval"
    assert response.json()["degraded"] is True
    assert [source["id"] for source in response.json()["sources"]] == ["H26#5.3"]
    assert "ProviderError" in caplog.text
    for value in (PROVIDER_DETAIL, QUESTION, SESSION, ADMIN_KEY):
        assert value not in caplog.text


@pytest.mark.parametrize(
    "question",
    [QUESTION, "What are the previous exam rules?", "Show me the library hours"],
)
def test_normal_questions_are_not_flagged_by_guard(question):
    assert looks_like_injection(question) is False


def test_guard_refusal_stops_before_routing(app_service, monkeypatch):
    route = Mock()
    monkeypatch.setattr("assistant_core.service.route", route)
    monkeypatch.setattr("assistant_core.service.looks_like_injection", lambda _: True)

    response = app_service.handle(Message(text=QUESTION))

    assert response.path == "abstain"
    assert response.answer == INJECTION_REPLY
    assert response.sources == []
    route.assert_not_called()
