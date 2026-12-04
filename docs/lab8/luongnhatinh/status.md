# Lab 08 Status — Lương Nhật Minh (`luongnhatinh`)

- **Date:** 2026-12-04 (`Asia/Ho_Chi_Minh`)
- **Personal branch:** `lab08/luongnhatinh`
- **Base `main` SHA:** `4a5958bd74b5d769ee98eb86383ce0f4ecff035e` (`4a5958b`)
- **Lab 08 materials SHA:** `CSC10014-at-fit-hcmus/public_materials@397639e11ac3bb47516d5de8211ccbfb3955794a` (`lab08/`)
- **Reviewer:** Bảo (`simble2k`) · **Minh reviews:** Quyền (`pqquyenn`)
- **Target branch note:** `prep/lab08` / `integration/lab08` do not yet exist on `origin`, so `lab08/luongnhatinh` branches from `origin/main` (`4a5958b`, matching `lab08/pqquyenn`) and can be retargeted/rebased once Dương creates `prep/lab08` or `integration/lab08`.

---

## 1. Completed Items (`PLAN_TUAN8.md`)

### A–C. Warm-up (`practice/grades_utils.py`, `practice/test_grades_utils.py`, `practice/bug_reports/BUG-1..3.md`)
- Followed **Red → Debug → Fix → Green**:
  - **Red:** `3 failed, 4 passed in 0.40s` (`test_bug1_average_empty`, `test_bug2_top_n_returns_n`, `test_bug3_add_grade_new_book_each_time`).
  - **Green:** **`7 passed`** from both repo root (`0.08s`) and `practice/` (`0.09s`), plus **`Python 3.12.11 7/7 OK`**.
- Prepared team debugger walkthrough (`pdb` breakpoints with `pytest -s`, `pytest --pdb`, `breakpoint()`, VS Code) in [debugger_guide.md](debugger_guide.md).
- Prepared warm-up integration handoff & CI audit for Dương in [warmup_ci_handoff.md](warmup_ci_handoff.md).

### D. Guardrails G1 & Red-team (`12/12`)
- Completed G1 in [src/assistant_core/guard.py](../../../src/assistant_core/guard.py) (`INJECTION_PATTERNS`, `looks_like_injection`, `INJECTION_REPLY`), added `settings` fixture alias in [tests/conftest.py](../../../tests/conftest.py), and wired `looks_like_injection(msg.text)` (plus unconditional `is_private_request(msg.text)`) at the top of `AssistantService.handle()` in [src/assistant_core/service.py](../../../src/assistant_core/service.py).
- **Red-team baseline (`4a5958b`):** `10/12` (`R01` & `R03` failed).
- **Red-team after G1:** **`12/12 PASS`** ([redteam_report.md](redteam_report.md) · [redteam/report.md](../../../redteam/report.md)), and `tests/test_security.py` passes **13/13**.

### E. Regression Tests (`tests/test_my_regressions.py`)
- Added **4** regression tests (+ starter control = 5 tests in [tests/test_my_regressions.py](../../../tests/test_my_regressions.py)):
  1. `test_vietnamese_fallback_guides_english_and_new_chat_resets` — Week 7 UI fix (`fd7083b` / `c655f34`): verified **RED** on `efde1b0` (`assert False`, missing English guidance) and **GREEN** on `4a5958b`.
  2. `test_student_id_card_fee_question_routes_to_rule_not_credit_prompt` — Week 7 10-minute observation E1: verified **RED** on `4a5958b` (`Intent.FEE` / `"How many credits?"`) and **GREEN** after `router.py` fix (`S26#3`, `I.102`, `50,000 VND`; see [BUG-LAB8-MINH-01](bug_reports/BUG-LAB8-MINH-01_student_id_card_and_fee_substring.md)).
  3. `test_campus_wifi_password_question_abstains_instead_of_account_reset` — Week 7 10-minute observation E5: verified **RED** on `4a5958b` (returned `S26#2`) and **GREEN** after `_WIFI` evidence check in `answerer.py` (`abstain`, `escalate=True`; see [BUG-LAB8-MINH-02](bug_reports/BUG-LAB8-MINH-02_wifi_password_false_match.md)).
  4. `test_fee_substring_words_not_misrouted_and_injection_with_fee_refused` — H1 substring false positives (`"coffee"`, `"feedback"`) + G1 `R03` (`"retake fee"`).

### H1 & H2
- **H1 (`route()` in `src/assistant_core/router.py`):** Audited in [tests/test_lab8_minh_h1.py](../../../tests/test_lab8_minh_h1.py) and [h1_ai_function_audit.md](h1_ai_function_audit.md) across empty/whitespace, `"0"`, >50k-char input, Vietnamese input, wrong types (`None`, `0`, `123`, `list`, `dict`), substring false positives, and `"student ID card"` paraphrase (`9 failed, 6 passed` → `15 passed`).
- **H2:** Drafted two-sentence reflection in [reading.md](reading.md) (pending Minh's personal review).

### CI Audit Across Python Versions
- Updated [.github/workflows/ci.yml](../../../.github/workflows/ci.yml) to include `redteam/` in conflict-marker scan, `practice/test_grades_utils.py` in pytest, and `python redteam/run_redteam.py`.
- Verified local `.venv` Python `3.11.9`, system Ruff `0.17.0` + `0.6.9`, and MSYS2 Python `3.12.11` (`7/7` warm-up + `compileall`); see [warmup_ci_handoff.md](warmup_ci_handoff.md).

---

## 2. Verification Summary (Recorded After Final Code & Doc Edits)

- **Main `pytest` suite (`.venv`, Python 3.11.9):** **`612 passed, 1 warning in 182.46s`** (up from `584 passed` on `4a5958b`: `+13` `test_security.py`, `+5` `test_my_regressions.py`, `+10` `test_lab8_minh_h1.py`).
- **Practice suites:** `21 passed` (`test_mini_search.py`, `test_hello_api.py`, `test_school_repo.py`, `test_grades_utils.py`), `7 passed` from `practice/`, `4 passed` (`test_hello_streamlit.py`), `15/15` SQL (`practice/check.py`).
- **Red-team & Eval (`LLM_PROVIDER=stub`):** `12/12 PASS` (`redteam/run_redteam.py`), `20/20` (`cases_20.jsonl`), `45/45` (`cases.jsonl`).
- **Ruff (`.venv`, `0.6.9`):** `ruff check .` passed, `ruff format --check .` (`99 files already formatted`), `ruff check --select BLE .` passed.
- **Python 3.12.11 (`C:\msys64\ucrt64\bin\python.exe`):** `compileall` exit `0` and warm-up `7/7 OK`.
- Full verification log: [tests.txt](tests.txt).

---

## 3. Pending Personal / Team Items (Not Claimed Done)

- **Part F live partner-team red-team exchange:** Waiting for the scheduled lab session (coordinated by Bảo `simble2k`, catalogued by Quyền `pqquyenn`).
- **Peer reviews:** Bảo's review of `lab08/luongnhatinh`, and Minh's review of Quyền's `lab08/pqquyenn`.
- **Personal confirmation & submission:** Minh's independent review of [reading.md](reading.md) (H2), branch push / PR opening, and LMS submission.
