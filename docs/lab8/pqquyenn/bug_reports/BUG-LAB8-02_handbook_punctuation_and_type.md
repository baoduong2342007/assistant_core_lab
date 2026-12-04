# BUG-LAB8-02: Handbook.search misroutes thesis query with trailing punctuation and crashes with AttributeError on non-string input

**Found by:** `pqquyenn` (during H1 AI-function audit)   **Date:** 2026-12-02   **Severity:** major
**Where:** retrieval / data (`src/assistant_core/knowledge.py`)

## Steps to reproduce
1. Load `Handbook.from_json(Path("data/handbook.json"))` on `4a5958b`.
2. Call `hb.search("Can I register my thesis?")` and `hb.search("thesis?")`.
3. Call `hb.search(None)` or `hb.search(123)`.

## Expected
- `hb.search("Can I register my thesis?")` and `hb.search("thesis?")` return `H26-5.3` (`Thesis registration`).
- Non-string input raises an explicit `TypeError("query must be a string")` rather than failing inside `.lower()`.

## Actual (paste the exact output or error)
```text
hb.search('Can I register my thesis?') -> H26-4.2
hb.search('thesis?') -> None
hb.search(None) -> AttributeError: 'NoneType' object has no attribute 'lower'
```

## Evidence
- `tests/test_my_regressions.py::test_handbook_search_handles_trailing_punctuation_for_thesis`
- `tests/test_lab8_quyen_h1.py` (6 tests failed before fix)

## Cause (after investigation)
`Handbook.search()` used `query.lower().split()`, keeping trailing `?` attached to `"thesis?"`. Because `"thesis?"` did not match `"thesis"`, `H26-5.3` lost a match while `"register"` matched `H26-4.2` (`Retaking a course`). No input type check was present.

## Fix (commit / PR link) and regression test name
- Validated `isinstance(query, str)` and tokenized unique punctuation-stripped tokens via `dict.fromkeys(cleaned for raw in query.lower().split() if len(cleaned := raw.strip(string.punctuation)) > 3)` in `Handbook.search()` (`src/assistant_core/knowledge.py`).
- Regression tests: `tests/test_my_regressions.py::test_handbook_search_handles_trailing_punctuation_for_thesis` and `tests/test_lab8_quyen_h1.py::*`
