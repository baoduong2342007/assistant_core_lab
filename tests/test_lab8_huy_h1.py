"""H1 boundary checks for the AI-assisted credit parser."""

import pytest

from assistant_core.errors import InvalidRequest
from assistant_core.tools import parse_credits


def test_empty_query_needs_a_credit_count():
    with pytest.raises(InvalidRequest, match="How many credits"):
        parse_credits("")


def test_zero_is_parsed_as_zero():
    assert parse_credits("tuition for 0 credits") == (0, 0)


def test_large_integer_keeps_its_precision():
    credits = 10**79 + 1
    assert parse_credits(f"tuition for {credits} credits") == (credits, 0)


def test_vietnamese_credit_query_is_parsed():
    assert parse_credits("Học phí cho 18 tín chỉ") == (18, 0)


def test_non_text_query_gets_a_domain_error():
    with pytest.raises(InvalidRequest, match="text"):
        parse_credits(18)
