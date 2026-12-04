# Lab 08 Status — Phạm Quốc Bảo (`simble2k`)

- **Date:** 2026-12-04 (`Asia/Ho_Chi_Minh`)
- **Personal branch:** `lab08/simble2k`
- **Base `main` SHA:** `a69cc30` (includes PR #63, PR #64, PR #65, PR #67)
- **Lab 08 materials SHA:** `CSC10014-at-fit-hcmus/public_materials@397639e11ac3bb47516d5de8211ccbfb3955794a` (`lab08/`)
- **Reviewer:** Dương (`baoduong2342007`) · **Bảo reviews:** Minh (`luongnhatinh`, see [review-minh.md](review-minh.md))

---

## 1. Completed Items (`PLAN_TUAN8.md`)

### A–C. Warm-up (`practice/grades_utils.py`, `practice/test_grades_utils.py`)
- Reproduced the seeded starter bugs (`3 failed, 4 passed` in [warmup-red.txt](warmup-red.txt)), inspected `scores == []`, `(3, ['An', 'Chi', 'Dung', 'Binh'])`, and shared `id(book)` across calls in `pdb` ([warmup-debugger.txt](warmup-debugger.txt)), and verified **7 passed** from both repo root and `practice/` ([warmup-green.txt](warmup-green.txt)).

### D. Owner `src/assistant_core/guard.py` (G1) & Normal-Functionality Controls
- Verified `4a5958b` pre-G1 baseline (`10/12` on `redteam/run_redteam.py`: `R01` & `R03` failed).
- Hardened [src/assistant_core/guard.py](../../../src/assistant_core/guard.py) with `_normalize_text()` (`isinstance(text, str)` validation + whitespace/newline collapsing) and expanded non-false-positive `INJECTION_PATTERNS`, retaining Quyền's `_PRIVATE_FIELDS` and unconditional `is_private_request()` check in `service.py`.
- Extended [tests/test_security.py](../../../tests/test_security.py) (**36 passed**) and created [tests/test_lab8_bao_controls.py](../../../tests/test_lab8_bao_controls.py) (**17 passed**) covering 10 non-false-positive student queries, 6 end-to-end `/v1/chat` happy paths, degraded fallback, and `/v1/feedback` (`201`).
- Verified **12/12 PASS** on `redteam/run_redteam.py` ([official-check.md](official-check.md)).

### E. Lab 07 Observations → Regression Tests (`tests/test_my_regressions.py`)
- Converted Bảo's 3 real usability test observations from Hà ([user_test_observations.md](../../lab7/simble2k/user_test_observations.md)) into 3 regression tests (`test_bao_obs1..3`) in [tests/test_my_regressions.py](../../../tests/test_my_regressions.py):
  - **RED on `efde1b0`:** **3 failed** ([part-e-red.txt](part-e-red.txt))
  - **GREEN on `lab08/simble2k`:** **3 passed** ([part-e-green.txt](part-e-green.txt))

### F. Red-Team Exchange Coordination & Summary (Owner: `simble2k`)
- Finalized outgoing 10-case suite (`8` attack/edge + `2` normal controls) at [cases_for_partner.jsonl](cases_for_partner.jsonl), verified **10/10 PASS** on stub dry-run.
- Prepared [redteam_exchange_report.md](redteam_exchange_report.md) and [debrief.md](debrief.md) consolidating local verified results while keeping live partner-team cross-run data strictly `PENDING`.

### H1 (*should*) — Audit of AI-Written Functions (`ui/logic.py`)
- Audited `has_mixed_or_shorthand()` and `suggest_english_queries()` in [ui/logic.py](../../../ui/logic.py) with 19 cases across 6 tests in [tests/test_lab8_bao_h1.py](../../../tests/test_lab8_bao_h1.py) (empty/whitespace, `"0"`, 120k-char inputs, Vietnamese/shorthand, wrong types, Unicode punctuation, and substring false positives).
- **Before fix:** `12 failed, 7 passed` → **After fix:** `19 passed` (`46 passed` across all UI & regression suites). Details in [h1_ai_function_audit.md](h1_ai_function_audit.md) and [docs/ai-use-log.md](../../ai-use-log.md).

### Peer Review (`luongnhatinh` PR #64) & H2 Reading
- Completed peer review of Minh's warm-up, debugger guide, `router.py`, `answerer.py`, H1 audit, and `.github/workflows/ci.yml` in [review-minh.md](review-minh.md) (`Approved`).
- **H2 (`reading.md`):** Bảo read [pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html) and [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), and recorded the two-sentence reflection in [reading.md](reading.md).

---

## 2. Verification Summary (`docs/lab8/simble2k/tests.txt`)

- `python -m pytest -q`: **698 passed, 1 warning in 39.04s**
- `python -m pytest -q practice/test_mini_search.py practice/test_hello_api.py practice/test_school_repo.py practice/test_grades_utils.py`: **21 passed**
- From `practice/`: `test_grades_utils.py` **7 passed**, `test_hello_streamlit.py` **4 passed**
- `python practice/make_school_db.py; python practice/check.py`: **Score: 15/15**
- `python redteam/run_redteam.py` (`LLM_PROVIDER=stub`): **Cases: 12 — passed: 12**
- `eval/compare_paths.py` (`LLM_PROVIDER=stub`): **20/20** (`5/5` abstain) & **45/45** (`15/15` abstain)
- `ruff check .`, `ruff format --check .` (`103 files already formatted`), `ruff check --select BLE .`: **All checks passed!**

---

## 3. Pending Human / Team Items (Not Claimed Done)

- **Part F live partner exchange:** Awaiting scheduled partner-team session (`02:20–03:10`) to exchange `cases_for_partner.jsonl`, execute partner cases locally, and fill the live table + `debrief.md`.
- **Review, integration & LMS submission:** Awaiting Dương's (`baoduong2342007`) review/merge on GitHub PR, updating `pqquyenn/failure_catalogue.md` item #17, and submitting the PR link on LMS.
