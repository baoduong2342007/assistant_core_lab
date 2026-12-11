# Lab 09 Status — Phạm Quốc Bảo (`simble2k`)

- **Date:** 2026-12-11 (`Asia/Ho_Chi_Minh`)
- **Personal branch:** `lab09/simble2k-verification` → PR into `integration/lab09`
- **Base `main` SHA:** `0955e43866a355f223413552104dab0a8bcae812`
- **Lab 09 starter SHA:** `CSC10014-at-fit-hcmus/public_materials@584e2d8bcbc882eaf462c623fdd31f356560af4d` (`lab09/`)
- **Reviewer:** Dương (`baoduong2342007`) · **Bảo reviews:** Minh (`luongnhatinh`, see [review-minh.md](review-minh.md))

---

## 1. Completed Items (Phase 1 — Zero Blockers)

- **Docker pre-flight & personal D1–D4 warm-up:** Verified Docker `29.10.1` / Compose `v5.8.1`, `docker run --rm hello-world`, dual-container `hello-api:1.0` (`8000` & `8001` returning HTTP `200`), and `hello-api:1.1` layer-cache hit/invalidation experiments from an external scratch copy (keeping `practice/hello-docker/` untouched to avoid conflict with PR #70). See [warmup.md](warmup.md), [warmup-output.txt](warmup-output.txt), and [hello-lan.png](hello-lan.png).
- **Operational Runbook ([docs/runbook.md](../../runbook.md)):** Documented Docker Compose & non-Docker startup, `/health` + `docker compose ps` checks, SQLite volume persistence across `down` → `up -d`, troubleshooting table (wrong port, wrong internal `ASSISTANT_API_URL`, non-root `/data` volume permission errors, missing KB, 500/401 errors), immutable image-tag + `git revert` rollback procedures, and secrets hygiene.
- **Deployment Evidence Worksheet ([lab09/worksheets/deployment_evidence.md](../../../lab09/worksheets/deployment_evidence.md)):** Created from starter `584e2d8`, filled verified pre-flight environment & secrets policy, and kept all post-integration Compose/CI/tag items explicitly marked `PENDING`.
- **H2 Reading Reflection ([reading.md](reading.md)):** Read Docker Get Started (parts 1–2), GitHub Actions Quickstart, and Twelve-Factor App Factor X (Dev/prod parity), and recorded the required **2-sentence** reflection.
- **Part F Briefing & Team Coordination Prep:** Authored [part-f-brief.md](part-f-brief.md) (speaking notes for `/health`, SQLite volume persistence, and rollback), [review-minh.md](review-minh.md) (pre-review checklist for Minh's CI/checker PR), and [h1-coordination.md](h1-coordination.md) (team guide for H1 failed-release simulation).

---

## 2. Pending Phase 2 Items (Awaiting Teammates / Integration — Not Claimed Done)

- **Peer review of Minh (`lab09/luongnhatinh-ci`):** Review `.github/workflows/ci.yml` and `scripts/check_lab9.py` once PR is opened and update [review-minh.md](review-minh.md).
- **Independent Clean-Clone Compose Verification:** Clone fresh copy at Quyền's / `integration/lab09` SHA once Huy (`Dockerfile`), Quyền (`compose.yaml`, `Dockerfile.ui`), and Minh (`ci.yml`, `check_lab9.py`) are ready; verify `docker compose up --build`, `docker compose ps` (`api` healthy), `/health`, UI chat + feedback (`request_id`), and `GET /v1/feedback` persistence after `docker compose down` → `docker compose up -d`; finalize [lab09/worksheets/deployment_evidence.md](../../../lab09/worksheets/deployment_evidence.md) and mark PR Ready for Review.
- **H1 Failed Release Simulation (`lab09/simble2k-h1`):** Execute once `test` + `docker` CI jobs are active and green on `main` (or `integration/lab09`) and complete `docs/lab9/simble2k/failed_release.md`.
- **Final Pre-Tag Release Verification (`main` → `v0.9-deploy`):** Re-verify clean clone, `check_lab9.py` (`0 to fix`), and green `test` + `docker` CI on the exact `main` commit and post confirmation to PR #69.

---

## 3. AI Use Note

Used Antigravity (Gemini) to cross-check repository contracts (`src/assistant_api/main.py`, `src/assistant_api/db.py`, `ui/api_client.py`, `.env.example`), run the scratch Docker D1–D4 verification commands, and draft the runbook, worksheet template, and personal evidence docs. Every command output, screenshot, and claim was verified directly against live tool execution; pending Phase 2 items are explicitly marked `PENDING`.
