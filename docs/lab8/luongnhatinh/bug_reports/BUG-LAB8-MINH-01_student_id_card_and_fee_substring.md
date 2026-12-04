# BUG-LAB8-MINH-01: `route()` misroutes `"student ID card ... fee"` and `"coffee"`/`"feedback"` to `Intent.FEE`

**Found by:** Minh (`luongnhatinh`)   **Date:** 2026-12-04 (originally observed 2026-11-25 in Lab 07 H1 E1)   **Severity:** major
**Where:** retrieval / router (`src/assistant_core/router.py`)

## Steps to reproduce
1. Call `build_service(settings).handle(Message(text="Where do I go to reissue a misplaced student ID card, and how much is the fee?"))`.
2. Or call `route("Where can I buy coffee?", OFFICE_NAMES, policy_search=True)` / `route(None, OFFICE_NAMES)`.

## Expected
- `"student ID card ... fee"` routes to `Intent.RULE` and answers with `S26#3` (`Student Affairs, room I.102`, `50,000 VND`).
- `"coffee"` and `"feedback"` route to `Intent.RULE` rather than `Intent.FEE`.
- Non-string inputs raise `TypeError` instead of `AttributeError`.

## Actual (paste the exact output or error)
- `Response(answer='How many credits?', intent=<Intent.FEE: 'fee'>, sources=[], ...)`
- `route('Where can I buy coffee?', ..., policy_search=True)` → `Intent.FEE`
- `route(None, ...)` → `AttributeError: 'NoneType' object has no attribute 'lower'`

## Evidence
- `tests/test_my_regressions.py::test_student_id_card_fee_question_routes_to_rule_not_credit_prompt` (RED before fix, GREEN after)
- `tests/test_my_regressions.py::test_fee_substring_words_not_misrouted_and_injection_with_fee_refused`
- `tests/test_lab8_minh_h1.py::*`

## Cause (after investigation)
1. `router.py` only checked literal `"student card" in t` (missing `"student id card"`).
2. `router.py` checked substring `"fee" in t` instead of word boundaries `\b(?:fees?|tuitions?)\b`.
3. `route()` and `is_tuition_deadline()` did not validate `isinstance(text, str)`.

## Fix (commit / PR link) and regression test name
- Fixed in `src/assistant_core/router.py` on branch `lab08/luongnhatinh`; regression tests `test_student_id_card_fee_question_routes_to_rule_not_credit_prompt`, `test_fee_substring_words_not_misrouted_and_injection_with_fee_refused`, and `tests/test_lab8_minh_h1.py`.
