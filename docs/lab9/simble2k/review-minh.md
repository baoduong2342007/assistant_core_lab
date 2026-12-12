# Peer Review — Minh (`luongnhatinh`, Lab 09 CI & Checker)

- **Reviewer:** Phạm Quốc Bảo (`simble2k`)
- **Target branch / PR:** `lab09/luongnhatinh-ci` → `integration/lab09` ([PR #73](https://github.com/baoduong2342007/assistant_core_lab/pull/73), commit `17701d314486953ace606a8e4cdbc1f678b98fbe`, **MERGED**)
- **Owned files reviewed:** `.github/workflows/ci.yml`, `scripts/check_lab9.py`
- **Reference checklist:** `PLAN_TUAN9.md` (Section 2 · Minh) & starter `584e2d8/lab09/starter/scripts/check_lab9.py`

---

## Verification Checklist

| # | Check Item | Expected | Status | Notes |
|---|---|---|---|---|
| 1 | Base lineage | Branched from `main@0955e43` and targets `integration/lab09` | **PASS** | PR #73 opened cleanly into `integration/lab09` and merged without conflicts. |
| 2 | Workflow triggers | Runs on `pull_request` to `integration/lab09` & `main`, and `push` to `main` | **PASS** | `on.push.branches: [main]` and `on.pull_request.branches: [main, integration/lab09]`. |
| 3 | Existing checks preserved | Keeps Python `3.10`/`3.12` matrix + practice tests, redteam, eval smoke check, SQL check, and Ruff lint/format/BLE | **PASS** | All existing `test-and-lint` matrix checks retained on Python `3.10` and `3.12`. |
| 4 | Checker regex compliance | Contains a standalone `run: pytest -q` step (matched by `re.search(r"run:\s*pytest", ci_text)` in `check_lab9.py`) | **PASS** | Dedicated `Unit and integration tests` step runs `pytest -q`. |
| 5 | Aggregated `test` job | Summarizes matrix results under job named `test` and fails if any matrix leg fails/cancels | **PASS** | `test` uses `needs: test-and-lint` + `if: always()` and exits `1` whenever `needs.test-and-lint.result != "success"`. |
| 6 | Gated `docker` job | Uses `needs: test` so `docker` is skipped whenever `test` fails | **PASS** | `docker` declares `needs: test` with no `if: always()`. |
| 7 | Docker build & smoke test | Builds API and UI tagged `${{ github.sha }}`, starts API in stub mode (`LLM_PROVIDER=stub`), polls `/health` with timeout, and exits non-zero if HTTP 200 is not reached in time | **PASS** | Builds `study-assistant-api:${{ github.sha }}` and `study-assistant-ui:${{ github.sha }}`, runs API with `-e LLM_PROVIDER=stub`, polls `/health` up to 20s (exits `1` + prints `docker logs api` on timeout), and also smoke-tests `POST /v1/chat`. |
| 8 | `scripts/check_lab9.py` | Matches starter `584e2d8`, runs from repo root with `PyYAML`, reports `0 to fix` once combined with Huy + Quyền PRs | **PASS** | Verified directly on clean clone `integration/lab09@37851b5` → **`19 OK, 0 to fix`** (exit `0`). |
| 9 | Check names & evidence | GitHub tab Checks clearly exposes `test` and `docker` for branch protection on `main` | **PASS** | Confirmed on [CI run #48934907867](https://github.com/baoduong2342007/assistant_core_lab/actions/runs/48934907867): `test-and-lint (3.10)`, `test-and-lint (3.12)`, `test`, and `docker` all green. |

---

## Review Verdict

- **Status:** **APPROVED** (`simble2k` submitted GitHub approval on PR #73 at commit `17701d3`, verified live on `integration/lab09@37851b5`).
