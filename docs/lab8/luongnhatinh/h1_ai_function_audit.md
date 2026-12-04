# Lab 08 H1 — Audit of AI-Scaffolded Function `route()`

- **Author:** Lương Nhật Minh (`luongnhatinh`)
- **Audited function:** `route(text, office_names, *, policy_search=False)` (and helper `is_tuition_deadline(text)`) in [src/assistant_core/router.py](../../../src/assistant_core/router.py)
- **Origin in `docs/ai-use-log.md`:** Originally scaffolded with Antigravity AI on `2026-10-24` (Minh's deterministic tools & router module).
- **Test file:** [tests/test_lab8_minh_h1.py](../../../tests/test_lab8_minh_h1.py)

## 1. Edge-case test matrix (6 tests, 10 parametrized/distinct cases)

| Category | Test function | Input(s) | Before fix (`4a5958b`) | After fix (`lab08/luongnhatinh`) |
|---|---|---|---|---|
| Empty / whitespace | `test_h1_route_empty_and_whitespace_input` | `""`, `"   \n\t  "` | `Intent.RULE` (PASS) | `Intent.RULE` (PASS) |
| Zero (`"0"`) | `test_h1_route_zero_input` | `"0"` | `Intent.RULE` (PASS) | `Intent.RULE` (PASS) |
| Very large input (>50k chars) | `test_h1_route_very_large_input` | 3000x `"academic calendar "`, `"when " + "a"*50000 + " tuition"` | `Intent.RULE` / `Intent.FEE` (PASS) | `Intent.RULE` / `Intent.FEE` (PASS) |
| Vietnamese input | `test_h1_route_vietnamese_input` | `"học phí 18 tín chỉ và 2 môn học lại"`, `"mất thẻ sinh viên thì đến đâu làm lại"` | `Intent.RULE` (PASS) | `Intent.RULE` (PASS) |
| Wrong types | `test_h1_route_wrong_type_raises_type_error` | `None`, `0`, `123`, `["tuition"]`, `{"text": "hi"}` | **FAIL** (`AttributeError: ... has no attribute 'lower'`) | **PASS** (explicit `TypeError("text must be a string")`) |
| Substring false positives & paraphrase bug | `test_h1_route_fixes_fee_substring_and_student_id_card` | `"Where can I get coffee on campus?"`, `"How do I submit feedback?"`, `"Where do I go to reissue a misplaced student ID card, and how much is the fee?"` | **FAIL** (`Intent.FEE` → `"How many credits?"` because `"fee" in "coffee"` / `"feedback"` and `"student card" not in "...student id card..."`) | **PASS** (`Intent.RULE` for all three, while `"tuition for 18 credits..."` and `"fees for 15 credits"` stay `Intent.FEE`) |

## 2. Changes made to `src/assistant_core/router.py`

1. Guard both `is_tuition_deadline()` and `route()` with `if not isinstance(text, str): raise TypeError("text must be a string")` instead of crashing with `AttributeError`.
2. Match student card policy queries with `re.search(r"\bstudent(?:\s+id)?\s+card\b", t)` so `"student ID card"` + `"fee"` (observed in Minh's Week 7 10-minute test E1) routes to `Intent.RULE` (`S26#3`) rather than `Intent.FEE`.
3. Replace substring check `"fee" in t or "tuition" in t` with word-boundary regex `re.search(r"\b(?:fees?|tuitions?)\b", t)` so unrelated words containing `"fee"` (`"coffee"`, `"feedback"`) are not misrouted to `Intent.FEE`.
