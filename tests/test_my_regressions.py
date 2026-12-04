"""Part E: regressions for Huy's Lab 07 technical observations."""

import json
from pathlib import Path

import httpx
import pytest
from streamlit.testing.v1 import AppTest

from ui.api_client import AssistantClient

APP = Path(__file__).resolve().parents[1] / "ui" / "app.py"
REQUEST_ID = "synthetic-lab07-reply"
QUESTION = "Where can I replace my student card?"


@pytest.fixture
def chat_app(monkeypatch):
    feedback_requests = []
    feedback_status = [201]

    def handler(request):
        if request.url.path == "/health":
            return httpx.Response(200)
        assert request.url.path == "/v1/feedback"
        feedback_requests.append(json.loads(request.content))
        return httpx.Response(feedback_status[0])

    monkeypatch.setattr(
        "ui.api_client.AssistantClient",
        lambda *args: AssistantClient(*args, transport=httpx.MockTransport(handler)),
    )
    app = AppTest.from_file(str(APP)).run()
    app.session_state.messages = [
        {"role": "user", "content": QUESTION},
        {"role": "assistant", "content": "Contact Student Affairs.", "request_id": REQUEST_ID},
    ]
    app.run()
    assert not app.exception
    return app, feedback_requests, feedback_status


def test_failed_positive_feedback_keeps_action_available_for_retry(chat_app):
    app, feedback_requests, status = chat_app
    status[0] = 500
    helpful = next(button for button in app.button if button.label.startswith("👍"))
    helpful.click().run()

    assert REQUEST_ID not in app.session_state.rated
    assert [item["rating"] for item in feedback_requests] == [1]
    assert any(button.label.startswith("👍") for button in app.button)

    status[0] = 201
    next(button for button in app.button if button.label.startswith("👍")).click().run()
    assert REQUEST_ID in app.session_state.rated
    assert [item["rating"] for item in feedback_requests] == [1, 1]


def test_negative_feedback_button_submits_the_matching_request_id(chat_app):
    app, feedback_requests, _ = chat_app
    negative = [button for button in app.button if button.label.startswith("👎")]
    assert len(negative) == 1, "The answer needs a visible negative-feedback action."

    negative[0].click().run()

    assert [(item["request_id"], item["rating"]) for item in feedback_requests] == [(REQUEST_ID, -1)]


def test_incomplete_success_response_becomes_recoverable_chat_error():
    transport = httpx.MockTransport(lambda _: httpx.Response(200, json={"intent": "rule"}))
    client = AssistantClient(transport=transport)
    try:
        result = client.ask(QUESTION, "fake-session")
    finally:
        client._http.close()
    assert not result.ok
    assert "try again" in result.error.lower()
