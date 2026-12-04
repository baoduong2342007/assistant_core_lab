"""Lab 8 H1 boundary audit for AI-written helpers in ui/logic.py (Bảo / simble2k)."""

from __future__ import annotations

import pytest

from ui.logic import has_mixed_or_shorthand, suggest_english_queries


@pytest.mark.parametrize("text", ["", "   \t\n  ", "0"])
def test_h1_empty_whitespace_and_zero_string(text):
    assert has_mixed_or_shorthand(text) is False
    assert suggest_english_queries(text) == []


def test_h1_very_large_inputs():
    large_plain = "hello " * 20_000  # 120,000 characters
    assert has_mixed_or_shorthand(large_plain) is False
    assert suggest_english_queries(large_plain) == []

    large_thesis = ("notes " * 16_000) + "thesis"
    assert has_mixed_or_shorthand(large_thesis) is False
    assert suggest_english_queries(large_thesis) == ["Can I register my thesis with 118 credits?"]


@pytest.mark.parametrize(
    ("text", "expected_suggestions"),
    [
        ("118 credits có đăng kí làm khóa luận được kh", ["Can I register my thesis with 118 credits?"]),
        ("học phí 18 tín chỉ là bao nhiêu", ["Tuition for 18 credits and 2 retake"]),
        ("hoc phi bao nhieu", ["Tuition for 18 credits and 2 retake"]),
        ("thư viện ở đâu", ["Where is the library?"]),
    ],
)
def test_h1_vietnamese_and_shorthand_inputs(text, expected_suggestions):
    assert has_mixed_or_shorthand(text) is True
    assert suggest_english_queries(text) == expected_suggestions


@pytest.mark.parametrize("bad_input", [None, 0, 123, ["thesis"], {"text": "card"}])
def test_h1_wrong_types_raise_type_error(bad_input):
    with pytest.raises(TypeError, match="str"):
        has_mixed_or_shorthand(bad_input)  # type: ignore[arg-type]
    with pytest.raises(TypeError, match="str"):
        suggest_english_queries(bad_input)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "english_with_unicode_punct",
    [
        "Can I register my thesis — 118 credits?",
        "Where’s the library…",
        "Tuition for 18 credits – is that right?",
    ],
)
def test_h1_unicode_punctuation_in_english_not_flagged_as_vietnamese(english_with_unicode_punct):
    assert has_mixed_or_shorthand(english_with_unicode_punct) is False


@pytest.mark.parametrize(
    "unrelated_english",
    [
        "Where can I buy coffee?",
        "How do I submit feedback?",
        "Can I discard my draft?",
    ],
)
def test_h1_substring_words_do_not_trigger_false_suggestions(unrelated_english):
    assert suggest_english_queries(unrelated_english) == []
