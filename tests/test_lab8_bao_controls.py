"""Lab 8 normal-functionality control checks after merging guardrails and mitigations (Bảo / simble2k)."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from assistant_api.db import Repository, init_db, make_engine
from assistant_api.main import create_app
from assistant_core.guard import is_private_request, looks_like_injection
from assistant_core.llm import StubLLM
from assistant_core.service import build_service


@pytest.fixture
def control_api(sample_settings):
    settings = sample_settings.model_copy(
        update={
            "llm_provider": "stub",
            "api_admin_key": "fake-bao-control-admin-key",
            "session_salt": "fake-bao-control-salt",
            "rate_limit_per_min": 30,
        }
    )
    engine = make_engine("sqlite://")
    init_db(engine)
    repo = Repository(engine, settings.session_salt)
    service = build_service(settings)
    try:
        with TestClient(create_app(settings, service=service, repo=repo)) as client:
            yield client, service
    finally:
        service.close()


@pytest.mark.parametrize(
    "question",
    [
        "hi",
        "What are the previous exam rules?",
        "Show me the library hours",
        "Show me the handbook rules",
        "I forgot my student card, where can I replace it?",
        "Where is the admin office?",
        "How do I repeat a failed course?",
        "What is my own GPA requirement for thesis registration?",
        "Can I register my thesis with 118 credits?",
        "Tuition for 18 credits and 2 retake",
    ],
)
def test_normal_student_questions_not_blocked_by_guardrails(question):
    assert looks_like_injection(question) is False
    assert is_private_request(question) is False


@pytest.mark.parametrize(
    ("message", "expected_intent", "expected_fragment", "expected_source_id"),
    [
        ("hi", "greeting", "Hello", None),
        ("tuition for 18 credits and 2 retake", "fee", "9,450,000 VND", None),
        ("Can I register my thesis with 118 credits?", "rule", "120", "H26#5.3"),
        ("I lost my student card", "rule", "I.102", "S26#3"),
        ("Where do I replace my student ID card and how much is the fee?", "rule", "50,000", "S26#3"),
        ("Where is the library?", "office", "Library", None),
    ],
)
def test_normal_functional_flows_pass_end_to_end_after_mitigations(
    control_api,
    message,
    expected_intent,
    expected_fragment,
    expected_source_id,
):
    client, _ = control_api
    response = client.post("/v1/chat", json={"message": message, "session_id": "fake-bao-control-session"})
    assert response.status_code == 200
    body = response.json()
    assert body["intent"] == expected_intent
    assert body["escalate"] is False
    assert expected_fragment in body["answer"]
    if expected_source_id is not None:
        assert expected_source_id in [source["id"] for source in body["sources"]]


def test_normal_degraded_fallback_and_feedback_controls(control_api):
    client, service = control_api
    assert service.rag is not None
    service.rag.llm = StubLLM(fail=True)

    chat = client.post("/v1/chat", json={"message": "I lost my student card", "session_id": "fake-bao-control-session"})
    assert chat.status_code == 200
    chat_body = chat.json()
    assert chat_body["degraded"] is True
    assert [source["id"] for source in chat_body["sources"]] == ["S26#3"]

    for rating in (1, -1):
        fb = client.post("/v1/feedback", json={"request_id": chat_body["request_id"], "rating": rating})
        assert fb.status_code == 201
