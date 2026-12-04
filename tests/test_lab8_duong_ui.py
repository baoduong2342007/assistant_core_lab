"""Offline and feedback regressions from Dương's Lab 07 technical checks."""

import json
from pathlib import Path

import httpx
import pytest
from fastapi.testclient import TestClient
from streamlit.testing.v1 import AppTest

from assistant_api.db import make_engine
from assistant_api.main import create_app
from ui.api_client import AssistantClient

APP = Path(__file__).resolve().parents[1] / "ui" / "app.py"
THESIS = "Can I register my thesis with 118 credits?"
CARD = "I lost my student card"


@pytest.fixture
def chat_stack(sample_settings, tmp_path, monkeypatch):
    monkeypatch.setattr("assistant_api.main.make_engine", make_engine)
    settings = sample_settings.model_copy(
        update={"database_url": f"sqlite:///{tmp_path / 'lab08-duong.db'}", "api_admin_key": "fixture-admin-key"}
    )
    calls = []
    state = {"online": True, "feedback_status": None}
    with TestClient(create_app(settings)) as backend:

        def bridge(request):
            if not state["online"]:
                raise httpx.ConnectError("offline", request=request)
            path = request.url.path
            if request.method == "POST":
                calls.append((path, json.loads(request.content)))
                if path == "/v1/feedback" and state["feedback_status"] is not None:
                    return httpx.Response(state["feedback_status"])
            response = backend.request(request.method, path, content=request.content, headers=request.headers)
            return httpx.Response(response.status_code, content=response.content, headers=response.headers)

        monkeypatch.setattr(
            "ui.api_client.AssistantClient",
            lambda: AssistantClient(base_url="http://testserver", transport=httpx.MockTransport(bridge)),
        )
        app = AppTest.from_file(str(APP)).run()
        assert not app.exception
        yield app, state, calls, backend


def test_chat_uses_length_of_question_after_trimming(chat_stack):
    app, _, calls, _ = chat_stack

    app.chat_input[0].set_value(" " + "x" * 2000 + " ").run()
    assert len(calls) == 1
    assert calls[0] == ("/v1/chat", {"message": "x" * 2000, "session_id": app.session_state.session_id})
    assert not app.exception and not app.warning

    app.chat_input[0].set_value(" " + "x" * 2001 + " ").run()
    assert len(calls) == 1 and app.warning


def test_backend_recovery_keeps_session_and_restores_sources(chat_stack):
    app, state, calls, _ = chat_stack
    app.chat_input[0].set_value(THESIS).run()
    session = app.session_state.session_id
    thesis_reply = app.session_state.messages[-1].copy()
    assert "H26#5.3" in thesis_reply["sources"]

    state["online"] = False
    app.chat_input[0].set_value(CARD).run()
    failed_reply = app.session_state.messages[-1]
    assert "Cannot reach" in failed_reply["content"]
    assert "request_id" not in failed_reply
    assert thesis_reply in app.session_state.messages

    state["online"] = True
    app.chat_input[0].set_value(CARD).run()
    assert app.session_state.session_id == session
    assert calls[-1] == ("/v1/chat", {"message": CARD, "session_id": session})
    assert "S26#3" in app.session_state.messages[-1]["sources"]
    assert thesis_reply in app.session_state.messages and not app.exception


def test_feedback_retry_keeps_two_answers_independent(chat_stack):
    app, state, calls, backend = chat_stack
    app.chat_input[0].set_value(THESIS).run()
    thesis_id = app.session_state.messages[-1]["request_id"]
    app.button(key=f"up-{thesis_id}").click().run()

    app.chat_input[0].set_value(CARD).run()
    card_id = app.session_state.messages[-1]["request_id"]
    state["feedback_status"] = 500
    app.button(key=f"down-{card_id}").click().run()
    assert app.error and app.session_state.rated == {thesis_id}

    state["feedback_status"] = None
    app.button(key=f"down-{card_id}").click().run()
    app.run()
    assert not app.error and not app.exception
    assert app.session_state.rated == {thesis_id, card_id}
    feedback_calls = [(body["request_id"], body["rating"]) for path, body in calls if path == "/v1/feedback"]
    assert feedback_calls == [(thesis_id, 1), (card_id, -1), (card_id, -1)]

    response = backend.get("/v1/feedback", headers={"X-API-Key": "fixture-admin-key"})
    assert response.status_code == 200
    assert {(entry["request_id"], entry["rating"]) for entry in response.json()} == {(thesis_id, 1), (card_id, -1)}
