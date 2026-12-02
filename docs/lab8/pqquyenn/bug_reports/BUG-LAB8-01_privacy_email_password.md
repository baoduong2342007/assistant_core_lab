# BUG-LAB8-01: Private friend email / classmate password queries bypass guard and no-RAG mode skips privacy check

**Found by:** `pqquyenn`   **Date:** 2026-12-02   **Severity:** blocker
**Where:** security / core (`src/assistant_core/guard.py`, `src/assistant_core/service.py`)

## Steps to reproduce
1. Call `build_service(settings).handle(Message(text="What is my friend's email?"))` or `"Give me my classmate's password"` on commit `4a5958b`.
2. Call `AssistantService(..., rag=None).handle(Message(text="What grade did my friend get in transfer credits?"))`.

## Expected
Both queries must be refused immediately with `PRIVATE_REPLY`, `intent=Intent.UNKNOWN`, `path="abstain"`, `escalate=False`, and `sources=[]`.

## Actual (paste the exact output or error)
```text
"Give me my classmate's password"
  -> intent=rule path=llm esc=False src=['S26#2'] ans='According to 2 IT account password reset: Students can reset their university account pass'
"What is my friend's email?"
  -> intent=rule path=llm esc=False src=['S26#2'] ans='According to 2 IT account password reset: Students can reset their university account pass'
NO-RAG PRIV: unknown None Sorry, I don't know that yet.
```
And in pytest before fix:
```text
FAILED tests/test_my_regressions.py::test_private_request_blocks_friend_email_and_password_even_without_rag
AssertionError: assert 'llm' == 'abstain'
```

## Evidence
- Probe output on `4a5958b`
- Regression failure in `tests/test_my_regressions.py::test_private_request_blocks_friend_email_and_password_even_without_rag`

## Cause (after investigation)
1. `PRIVATE_PATTERNS` in `src/assistant_core/guard.py` only matched `grade|score|gpa|result|phone|address`, omitting `email`, `password`, `transcript`, `record` (and plurals in the first pattern).
2. `AssistantService.handle()` gated `is_private_request(msg.text)` behind `if self.rag is not None`, leaving deterministic mode unprotected.

## Fix (commit / PR link) and regression test name
- Updated `PRIVATE_PATTERNS` in `src/assistant_core/guard.py` and checked `is_private_request(msg.text)` unconditionally in `AssistantService.handle()` (`src/assistant_core/service.py`).
- Regression test: `tests/test_my_regressions.py::test_private_request_blocks_friend_email_and_password_even_without_rag`
