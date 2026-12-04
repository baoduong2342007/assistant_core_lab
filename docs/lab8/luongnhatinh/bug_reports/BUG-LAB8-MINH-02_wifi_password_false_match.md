# BUG-LAB8-MINH-02: `"What is the campus Wi-Fi password?"` returns IT account password reset (`S26#2`) instead of abstaining

**Found by:** Minh (`luongnhatinh`)   **Date:** 2026-12-04 (originally observed 2026-11-25 in Lab 07 H1 E5)   **Severity:** major
**Where:** retrieval (`src/assistant_core/rag/answerer.py`)

## Steps to reproduce
1. Call `build_service(settings).handle(Message(text="What is the campus Wi-Fi password?"))` (with `LLM_PROVIDER=stub`).

## Expected
Abstain with `Intent.UNKNOWN`, `path="abstain"`, `escalate=True`, `sources=[]` because official documents have no campus Wi-Fi password policy.

## Actual (paste the exact output or error)
`Response(answer='According to 2 IT account password reset: Students can reset their university account password at the IT Helpdesk (room E.005) or online with their registered recovery email.', intent=<Intent.RULE: 'rule'>, sources=[Source(id='S26#2', title='2 IT account password reset')], degraded=False, path='llm', escalate=False, confidence=0.7)`

## Evidence
- `tests/test_my_regressions.py::test_campus_wifi_password_question_abstains_instead_of_account_reset` (RED on `4a5958b`, GREEN after fix)

## Cause (after investigation)
BM25 matched `"password"` in `S26#2` with score `>= 2.0`, and `_required_evidence()` in `src/assistant_core/rag/answerer.py` checked exam/library device keywords but did not require `wi-fi`/`wifi` evidence when the question asked about Wi-Fi.

## Fix (commit / PR link) and regression test name
- Added `_WIFI = re.compile(r"\bwi-?fi\b", re.IGNORECASE)` requirement to `_required_evidence()` in `src/assistant_core/rag/answerer.py` on branch `lab08/luongnhatinh`; regression test `test_campus_wifi_password_question_abstains_instead_of_account_reset`.
