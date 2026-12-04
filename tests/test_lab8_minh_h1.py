"""Lab 8 H1: edge-case audit of AI-scaffolded `route()` in `src/assistant_core/router.py`."""

from __future__ import annotations

import pytest

from assistant_core.models import Intent
from assistant_core.router import route

OFFICE_NAMES = {"training office", "student affairs", "library", "it helpdesk"}


def test_h1_route_empty_and_whitespace_input():
    assert route("", OFFICE_NAMES) is Intent.RULE
    assert route("   \n\t  ", OFFICE_NAMES, policy_search=True) is Intent.RULE


def test_h1_route_zero_input():
    assert route("0", OFFICE_NAMES) is Intent.RULE
    assert route("0", OFFICE_NAMES, policy_search=True) is Intent.RULE


def test_h1_route_very_large_input():
    large_rule = ("academic calendar " * 3000).strip()
    assert len(large_rule) > 50_000
    assert route(large_rule, OFFICE_NAMES, policy_search=True) is Intent.RULE

    large_fee = ("when " + "a" * 50_000 + " tuition").strip()
    assert route(large_fee, OFFICE_NAMES, policy_search=True) is Intent.FEE


def test_h1_route_vietnamese_input():
    assert route("học phí 18 tín chỉ và 2 môn học lại", OFFICE_NAMES, policy_search=True) is Intent.RULE
    assert route("mất thẻ sinh viên thì đến đâu làm lại", OFFICE_NAMES, policy_search=True) is Intent.RULE


@pytest.mark.parametrize("bad_input", [None, 0, 123, ["tuition"], {"text": "hi"}])
def test_h1_route_wrong_type_raises_type_error(bad_input):
    with pytest.raises(TypeError, match="text must be a string"):
        route(bad_input, OFFICE_NAMES)


def test_h1_route_fixes_fee_substring_and_student_id_card():
    # Substring false positives discovered during H1 audit ("coffee", "feedback" contain "fee")
    assert route("Where can I get coffee on campus?", OFFICE_NAMES, policy_search=True) is Intent.RULE
    assert route("How do I submit feedback?", OFFICE_NAMES, policy_search=True) is Intent.RULE
    # Student ID card paraphrase discovered in Week 7 10-minute observation E1
    assert (
        route(
            "Where do I go to reissue a misplaced student ID card, and how much is the fee?",
            OFFICE_NAMES,
            policy_search=True,
        )
        is Intent.RULE
    )
    # Normal fee calculations continue to route to Intent.FEE
    assert route("tuition for 18 credits and 2 retake", OFFICE_NAMES, policy_search=True) is Intent.FEE
    assert route("fees for 15 credits", OFFICE_NAMES, policy_search=True) is Intent.FEE
