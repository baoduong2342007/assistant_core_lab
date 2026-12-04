# Peer Review Notes for Quyền (`origin/lab08/pqquyenn`)

> **Status:** Verified locally against `origin/lab08/pqquyenn@fb0fd19` by Minh (`luongnhatinh`, assigned reviewer of `pqquyenn` in `PLAN_TUAN8.md`). No open GitHub PR exists for `lab08/pqquyenn` yet; once Quyền opens the PR, post this review / submit GitHub approval on the PR.

- **Commit reviewed:** `fb0fd19` (`origin/lab08/pqquyenn`, branched from `main@4a5958b`).
- **Independent local verification on `fb0fd19` (isolated worktree):**
  - `ruff check .` → `All checks passed!`
  - `ruff format --check .` → `99 files already formatted`
  - `pytest -q practice/test_grades_utils.py tests/test_security.py tests/test_my_regressions.py tests/test_lab8_quyen_h1.py` → **`36 passed`**
  - `LLM_PROVIDER=stub python redteam/run_redteam.py` → **`12/12 PASS`**
- **What looks solid:**
  1. `practice/grades_utils.py` and `practice/test_grades_utils.py` fix all 3 seeded bugs (`BUG-1..3`) with 7 tests passing cleanly.
  2. `G1` in `src/assistant_core/guard.py` and `src/assistant_core/service.py` covers `R01..R03` and `test_security.py` without breaking normal queries, and `is_private_request()` is tightened to handle `email`/`password`/`transcript`/`record` even when `rag is None`.
  3. `Handbook.search()` H1 audit (`tests/test_lab8_quyen_h1.py`) cleanly fixes non-string `AttributeError` (raising `TypeError`) and trailing punctuation misrouting (`"Can I register my thesis?"` → `H26-5.3`).
  4. `RagAnswerer.answer()` deduplicates `draft.source_ids` via `dict.fromkeys(...)` while preserving fallback behavior.
  5. `failure_catalogue.md` and `redteam_exchange.md` / `cases_for_partner_draft.jsonl` are cleanly structured and honestly mark live Part F exchange and teammate entries as `PENDING`.
- **Integration notes for Dương (`integration/lab08`) when merging alongside `lab08/luongnhatinh`:**
  - `src/assistant_core/rag/answerer.py`: Quyền modified line 126 (`dict.fromkeys(draft.source_ids)`); Minh modified lines 45 & 55 (`_WIFI` evidence check) — non-overlapping lines, clean merge.
  - `src/assistant_core/guard.py`: Both branches implement the same `G1` `INJECTION_PATTERNS`; keep Quyền's `_PRIVATE_FIELDS` expansion as well.
  - `tests/test_my_regressions.py`: Both branches add regression tests; merge both sets of regression tests (keep `test_example_greeting_still_works` once).
  - `.github/workflows/ci.yml`, `tests/conftest.py`, `practice/grades_utils.py`, `practice/test_grades_utils.py`, `redteam/`: Identical starter additions / CI steps.
