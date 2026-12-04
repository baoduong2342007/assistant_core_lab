# Lab 8 H1 — Edge-Case Audit of AI-Scaffolded Function (`Handbook.search`)

- **Selected function:** `Handbook.search(self, query: str) -> Rule | None` in [knowledge.py](../../../src/assistant_core/knowledge.py#L95-L115).
- **Provenance in `docs/ai-use-log.md`:** Scaffolded on `2026-10-24` by Quyền (`pqquyenn`) with Antigravity AI (`Office CSV & Handbook JSON parser classes`).
- **Test file:** [test_lab8_quyen_h1.py](../../../tests/test_lab8_quyen_h1.py) (`10` parameterized test cases across `6` test functions).

## Edge cases tested (including all 5 required categories)

| Category | Test function | Input | Before fix (`4a5958b`) | After fix |
|---|---|---|---|---|
| Empty input | `test_h1_handbook_search_empty_input` | `""`, `"   \t\n  "` | `None` (PASS) | `None` (PASS) |
| Zero | `test_h1_handbook_search_zero_input` | `"0"` | `None` (PASS) | `None` (PASS) |
| Very large input | `test_h1_handbook_search_very_large_input` | `"thesis " * 20_000`, `"x" * 50_000` | `H26-5.3`, `None` (PASS, redundant repeated token loop) | `H26-5.3`, `None` (PASS, deduplicated tokens) |
| Vietnamese input | `test_h1_handbook_search_vietnamese_input` | `"khóa luận 118 tín chỉ"`, `"mất thẻ sinh viên ở đâu"` | `None` (PASS) | `None` (PASS) |
| Wrong types | `test_h1_handbook_search_wrong_type_raises_type_error` | `None`, `0`, `123`, `["thesis"]`, `{"query": "thesis"}` | **FAIL** (`AttributeError: ... has no attribute 'lower'`) | **PASS** (explicit `TypeError("query must be a string")`) |
| Trailing punctuation (discovered bug) | `test_h1_handbook_search_punctuation_finds_thesis_rule` | `"Can I register my thesis?"`, `"thesis?"` | **FAIL** (`H26-4.2` "Retaking a course" instead of `H26-5.3`, and `None` for `"thesis?"`) | **PASS** (`H26-5.3` for both) |

## Fix summary
1. Reject non-string inputs cleanly with `if not isinstance(query, str): raise TypeError("query must be a string")`.
2. Replace `query.lower().split()` with `dict.fromkeys(cleaned for raw in query.lower().split() if len(cleaned := raw.strip(string.punctuation)) > 3)` so edge punctuation no longer breaks keyword matching (while preserving hyphenated tokens such as `private-student-question`) and large repeated queries execute in `O(unique_tokens)` per rule.
