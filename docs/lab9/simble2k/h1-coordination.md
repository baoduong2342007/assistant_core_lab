# Lab 09 · H1 Coordination Guide (Simulate a Failed Release)

- **Coordinator:** Phạm Quốc Bảo (`simble2k`)
- **Starter worksheet:** `CSC10014-at-fit-hcmus/public_materials@584e2d8` (`lab09/worksheets/failed_release.md`)
- **Priority:** Recommended (*nên làm* per `PLAN_TUAN9.md`)

---

## Prerequisites (Wait Before Starting H1)
Do **not** open H1 branches until the Lab 09 CI workflow (both `test` and `docker` jobs) is merged and green on either:
- `main` (preferred after PR #69 merges), or
- `integration/lab09` (if practiced prior to `main` merge).

## Per-Member Steps
1. Create a personal H1 branch from the green base branch:
   ```sh
   git checkout -b lab09/<github-username>-h1 <green-base-branch>
   ```
2. Add one small, isolated, intentional failure — e.g., a temporary assertion failure in `tests/test_lab9_h1_<name>.py` or an intentional unused import caught by `ruff`.
3. Push and open a PR targeting the same base branch (`main` or `integration/lab09`).
4. Wait for GitHub Actions to finish red:
   - Record the **failing job & step** and paste the **key error line** from the log.
   - Confirm whether the **`docker` job ran** (expected: **skipped** because `needs: test` failed).
   - Take a **screenshot of the red Checks view**.
5. Fix or remove the intentional failure in a **new commit** (do **not** squash/amend — keep the failing commit in branch history for grading) and push to the same PR.
6. Wait for GitHub Actions to turn green (`test` and `docker` both green) and take a **screenshot of the green Checks view**.
7. Fill your personal worksheet at `docs/lab9/<github-username>/failed_release.md` with all five table answers, the fix commit link, and both screenshots.
8. Include the H1 PR link alongside your two-sentence H2 reflection on LMS before the deadline.
