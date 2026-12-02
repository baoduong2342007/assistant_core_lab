"""Lab 8 H1 edge-case audit for AI-scaffolded Handbook.search (src/assistant_core/knowledge.py)."""

from __future__ import annotations

import pytest

from assistant_core.knowledge import Handbook


@pytest.fixture
def handbook(project_root) -> Handbook:
    return Handbook.from_json(project_root / "data" / "handbook.json")


def test_h1_handbook_search_empty_input(handbook):
    assert handbook.search("") is None
    assert handbook.search("   \t\n  ") is None


def test_h1_handbook_search_zero_input(handbook):
    assert handbook.search("0") is None


def test_h1_handbook_search_very_large_input(handbook):
    matched = handbook.search("thesis " * 20_000)
    assert matched is not None
    assert matched.id == "H26-5.3"
    assert handbook.search("x" * 50_000) is None


def test_h1_handbook_search_vietnamese_input(handbook):
    assert handbook.search("khóa luận 118 tín chỉ") is None
    assert handbook.search("mất thẻ sinh viên ở đâu") is None


@pytest.mark.parametrize("bad_input", [None, 0, 123, ["thesis"], {"query": "thesis"}])
def test_h1_handbook_search_wrong_type_raises_type_error(handbook, bad_input):
    with pytest.raises(TypeError, match="query must be a string"):
        handbook.search(bad_input)


def test_h1_handbook_search_punctuation_finds_thesis_rule(handbook):
    assert handbook.search("Can I register my thesis?").id == "H26-5.3"
    assert handbook.search("thesis?").id == "H26-5.3"
    assert handbook.search("zzzz private-student-question") is None
