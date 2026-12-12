# Lab 9 homework — simulate a failed release (`simble2k`)

- **Branch:** `lab09/simble2k-h1` (branched from `integration/lab09@37851b5f92509448e366a59b0eac84769386a4ed`, where both `test` and `docker` were green)
- **Pull Request:** [PR #76 (`lab09/simble2k-h1` → `integration/lab09`)](https://github.com/baoduong2342007/assistant_core_lab/pull/76)
- **Intentional failing commit (preserved in branch history):** [`35dbda0`](https://github.com/baoduong2342007/assistant_core_lab/commit/35dbda06e353f5257ff7db655500161172ecffa4) — added `tests/test_lab9_h1_simble2k.py` with a deliberate assertion mismatch (`assert actual_credits == expected_credits` where `17 != 18`).
- **Fix commit:** [`7adba8a`](https://github.com/baoduong2342007/assistant_core_lab/commit/7adba8a078f858f679609f1761447e2ff88d9698) — removed the temporary simulation test file to restore green CI while keeping `35dbda0` in history.

| Question | Your answer |
|---|---|
| Which job failed? At which step? | `test-and-lint (3.10)` failed at step **`#6 Unit and integration tests`** (`pytest -q`), which caused `test-and-lint (3.12)` to be cancelled by matrix fail-fast, and then the aggregated **`test`** job failed at step **`#2 Check test-and-lint matrix result`** (`test-and-lint matrix failed (result=failure)`). Run: [CI #48935925144](https://github.com/baoduong2342007/assistant_core_lab/actions/runs/48935925144). |
| Paste the key error line from the log | `FAILED tests/test_lab9_h1_simble2k.py::test_lab9_h1_intentional_failure - AssertionError: Lab 09 H1 intentional failure: expected 18 credits` (`1 failed, 706 passed, 1 warning in 18.89s`) |
| Did the `docker` job run? Why / why not? | **No — `docker` was `skipped` (`0s`).** In `.github/workflows/ci.yml`, `docker` declares `needs: test` (without `if: always()`), so GitHub Actions automatically skips building and smoke-testing Docker images whenever the `test` gate fails. |
| Could this change be merged with branch protection on? | **No.** With branch protection requiring both `test` and `docker` status checks on `main`, GitHub blocks the Merge button until `test` passes and `docker` runs and succeeds. |
| How did you fix it (commit link)? | Removed the intentional failing simulation test in commit [`7adba8a078f858f679609f1761447e2ff88d9698`](https://github.com/baoduong2342007/assistant_core_lab/commit/7adba8a078f858f679609f1761447e2ff88d9698) (keeping failing commit `35dbda0` in branch history). The follow-up run [CI #48936072350](https://github.com/baoduong2342007/assistant_core_lab/actions/runs/48936072350) passed green across `test-and-lint (3.10)`, `test-and-lint (3.12)`, `test`, and `docker`. |

---

## Screenshots

### Red CI Run ([CI #48935925144](https://github.com/baoduong2342007/assistant_core_lab/actions/runs/48935925144) on `35dbda0`)
![H1 Red CI run showing test-and-lint (3.10) failed, test failed, and docker skipped](h1-ci-red.png)

### Green CI Run After Fix ([CI #48936072350](https://github.com/baoduong2342007/assistant_core_lab/actions/runs/48936072350) on `7adba8a`)
![H1 Green CI run showing test-and-lint (3.10/3.12), test, and docker all green](h1-ci-green.png)
