"""Edge cases for the AI-assisted CLI source formatting from Lab 03."""

import json

import pytest
from pydantic import ValidationError

from assistant_core.__main__ import format_output
from assistant_core.models import Intent, Response, Source


@pytest.mark.parametrize("answer", ["", "0", "a" * 100_000], ids=["empty", "zero", "large"])
def test_plain_output_without_sources_preserves_answer(answer):
    response = Response(answer=answer, intent=Intent.RULE)
    assert format_output(response, as_json=False, show_sources=True) == answer


def test_source_titles_and_vietnamese_answer_remain_readable():
    source = Source(id="S26#3", title="Cấp lại thẻ sinh viên")
    response = Response(answer="Đến Phòng Công tác sinh viên.", intent=Intent.RULE, sources=[source])

    assert format_output(response, as_json=False, show_sources=True) == (
        "Đến Phòng Công tác sinh viên.\nSources:\n- S26#3: Cấp lại thẻ sinh viên"
    )
    payload = format_output(response, as_json=True)
    assert "Cấp lại thẻ sinh viên" in payload
    assert json.loads(payload)["sources"] == [source.model_dump()]


def test_invalid_answer_type_rejected_at_formatter_input_boundary():
    with pytest.raises(ValidationError) as error:
        Response.model_validate({"answer": 0, "intent": "rule"})
    assert error.value.errors()[0]["loc"] == ("answer",)
