# Lab 08 · H1 Audit of AI-Written Functions (`simble2k`)

- **Owner:** Phạm Quốc Bảo (`simble2k`)
- **Date:** 2026-12-04 (`Asia/Ho_Chi_Minh`)
- **Audited Functions:** `has_mixed_or_shorthand()` and `suggest_english_queries()` in [ui/logic.py](../../../ui/logic.py) (originally AI-assisted in Lab 07 PR #63, commit `c655f34`, recorded in [docs/ai-use-log.md](../../ai-use-log.md))
- **Audit Test File:** [tests/test_lab8_bao_h1.py](../../../tests/test_lab8_bao_h1.py)

## 1. Edge Cases Tested (19 parametrized/unit cases across 6 test functions)

| Edge-case category | Inputs tested | Before fix (`origin/main@a69cc30`) | After fix (`lab08/simble2k`) |
|---|---|---|---|
| Empty & whitespace | `""`, `"   \t\n  "` | `False` / `[]` (PASS) | `False` / `[]` (PASS) |
| Zero string | `"0"` | `False` / `[]` (PASS) | `False` / `[]` (PASS) |
| Very large input | `120,000` chars plain English; `96,000+` chars ending with `"thesis"` | `False` / `["Can I register my thesis with 118 credits?"]` (PASS) | `False` / `["Can I register my thesis with 118 credits?"]` (PASS) |
| Vietnamese & shorthand | `"118 credits có đăng kí làm khóa luận được kh"`, `"học phí 18 tín chỉ là bao nhiêu"`, `"hoc phi bao nhieu"`, `"thư viện ở đâu"` | **FAIL** on `"học phí 18 tín chỉ là bao nhiêu"`: `"tín chỉ"` caused a false thesis suggestion ahead of tuition | All 4 PASS |
| Wrong types | `None`, `0`, `123`, `["thesis"]`, `{"text": "card"}` | **FAIL** (`'NoneType'/'int' object is not iterable`, `AttributeError: 'list'/'dict' object has no attribute 'lower'`) | All 5 PASS (`TypeError("text must be a str")`) |
| Unicode punctuation in English | `"Can I register my thesis — 118 credits?"`, `"Where’s the library…"`, `"Tuition for 18 credits – is that right?"` | **FAIL**: `ord(ch) > 127` flagged em-dash, en-dash, curly apostrophe, and ellipsis as Vietnamese | All 3 PASS (`False`) |
| Substring false positives | `"Where can I buy coffee?"`, `"How do I submit feedback?"`, `"Can I discard my draft?"` | **FAIL**: `"fee"` matched `"coffee"`/`"feedback"`, `"card"` matched `"discard"` | All 3 PASS (`[]`) |

- **Before fix (`tests/test_lab8_bao_h1.py`):** **12 failed, 7 passed**
- **After fix (`tests/test_lab8_bao_h1.py`):** **19 passed** (and **46 passed** across `test_lab8_bao_h1.py`, `test_lab7_bao_h1.py`, `test_ui.py`, and `test_my_regressions.py`).

## 2. Fixes Applied in `ui/logic.py`

1. Added explicit `isinstance(text, str)` validation raising `TypeError("text must be a str")` at the entry of `has_mixed_or_shorthand()` and `suggest_english_queries()`.
2. Changed `has_mixed_or_shorthand()` from `ord(ch) > 127` to `ch.isalpha() and ord(ch) > 127` so English sentences containing typographic punctuation (`—`, `–`, `’`, `…`) are not misclassified.
3. Replaced naive substring `in` matching in `_SUGGESTION_RULES` / `suggest_english_queries()` with boundary-safe regex patterns (`(?<!\w)...(?!\w)`) and removed bare `"credit"`/`"credits"`/`"tín chỉ"` triggers from the thesis suggestion rule so tuition questions mentioning credits do not receive thesis suggestions.
