# Peer Review — Lương Nhật Minh (`luongnhatinh`, PR #64)

- **Reviewer:** Phạm Quốc Bảo (`simble2k`, assigned reviewer in `PLAN_TUAN8.md` and `docs/team.md`)
- **Review Date:** 2026-12-04 (`Asia/Ho_Chi_Minh`)
- **Scope Reviewed (merged on `origin/main@bbbce1f` / `a69cc30`):**
  - Warm-up & debugger guide: `practice/grades_utils.py`, `practice/test_grades_utils.py`, `docs/lab8/luongnhatinh/debugger_guide.md`, `docs/lab8/luongnhatinh/warmup_ci_handoff.md`
  - Router & RAG mitigations: `src/assistant_core/router.py`, `src/assistant_core/rag/answerer.py`, `tests/test_lab8_minh_h1.py`, `tests/test_my_regressions.py`
  - CI audit: `.github/workflows/ci.yml`

## 1. Local Verification Run by Reviewer
- `.\.venv\Scripts\python.exe -m pytest -q tests/test_lab8_minh_h1.py practice/test_grades_utils.py` → **17 passed** (`10` Minh H1 cases + `7` warm-up tests).
- `.\.venv\Scripts\python.exe -m pytest -q tests/test_my_regressions.py` → passes including Minh's Week 7 / Lab 08 regression tests (`test_student_id_card_fee_question_routes_to_rule_not_credit_prompt`, `test_campus_wifi_password_question_abstains_instead_of_account_reset`, `test_fee_substring_words_not_misrouted_and_injection_with_fee_refused`).

## 2. Findings & Assessment
1. **Warm-up (`practice/grades_utils.py`, `practice/test_grades_utils.py`) — Approved:**
   - All three seeded bugs (`average([])`, `top_n` off-by-one/ties/`n<=0`, `add_grade` mutable default `book=None`) are cleanly fixed and covered from both repo root and `practice/`.
   - `debugger_guide.md` accurately documents `-s` requirement for `pytest` with `pdb`, breakpoints, `pytest --pdb`, and VS Code GUI debugging.
2. **Router & Evidence Guard (`src/assistant_core/router.py`, `src/assistant_core/rag/answerer.py`) — Approved:**
   - Word-boundary fee matching (`\b(?:fees?|tuitions?)\b`) prevents substring false positives on `"coffee"` and `"feedback"`, and `\bstudent(?:\s+id)?\s+card\b` routes student ID card fee questions to `S26#3` instead of `"How many credits?"`.
   - Non-string input to `route()` raises `TypeError("text must be a string")`.
   - `_WIFI` evidence check in `_required_evidence()` prevents `"What is the campus Wi-Fi password?"` from falsely matching IT account password reset (`S26#2`).
3. **CI Audit (`.github/workflows/ci.yml`) — Approved:**
   - Adds `redteam/` to conflict-marker scan, runs `practice/test_grades_utils.py`, and executes `python redteam/run_redteam.py` with `LLM_PROVIDER: stub` across Python `3.10` and `3.12`.

**Verdict:** **Approved** (clean code, clear test coverage, and zero regressions).
