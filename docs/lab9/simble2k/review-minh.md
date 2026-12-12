# Peer Review — Minh (`luongnhatinh`, Lab 09 CI & Checker)

- **Reviewer:** Phạm Quốc Bảo (`simble2k`)
- **Target branch / PR:** `lab09/luongnhatinh-ci` → `integration/lab09` (`PENDING — PR not yet opened`)
- **Owned files under review:** `.github/workflows/ci.yml`, `scripts/check_lab9.py`
- **Reference checklist:** `PLAN_TUAN9.md` (Section 2 · Minh) & starter `584e2d8/lab09/starter/scripts/check_lab9.py`

---

## Pre-Review Verification Checklist

| # | Check Item | Expected | Status | Notes |
|---|---|---|---|---|
| 1 | Base lineage | Branched from `main@0955e43` and targets `integration/lab09` | `PENDING` | |
| 2 | Workflow triggers | Runs on `pull_request` to `integration/lab09` & `main`, and `push` to `main` | `PENDING` | |
| 3 | Existing checks preserved | Keeps Python `3.10`/`3.12` matrix + practice tests, redteam, eval smoke check, SQL check, and Ruff lint/format/BLE | `PENDING` | |
| 4 | Checker regex compliance | Contains a standalone `run: pytest -q` step (matched by `re.search(r"run:\s*pytest", ci_text)` in `check_lab9.py`) | `PENDING` | |
| 5 | Aggregated `test` job | Summarizes matrix results under job named `test` and fails if any matrix leg fails/cancels | `PENDING` | |
| 6 | Gated `docker` job | Uses `needs: test` so `docker` is skipped whenever `test` fails | `PENDING` | |
| 7 | Docker build & smoke test | Builds API and UI tagged `${{ github.sha }}`, starts API in stub mode (`LLM_PROVIDER=stub`), polls `/health` with timeout, and exits non-zero if HTTP 200 is not reached in time | `PENDING` | |
| 8 | `scripts/check_lab9.py` | Matches starter `584e2d8`, runs from repo root with `PyYAML`, reports `0 to fix` once combined with Huy + Quyền PRs | `PENDING` | |
| 9 | Check names & evidence | GitHub tab Checks clearly exposes `test` and `docker` for branch protection on `main` | `PENDING` | |

---

## Review Verdict

- **Status:** `PENDING` — awaiting Minh's PR on `lab09/luongnhatinh-ci`.
