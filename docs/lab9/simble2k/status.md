# Lab 09 Status — Phạm Quốc Bảo (`simble2k`)

- **Date:** 2026-12-12 (`Asia/Ho_Chi_Minh`)
- **Phase 1 branch / PR:** `lab09/simble2k-verification` ([PR #71](https://github.com/baoduong2342007/assistant_core_lab/pull/71), **MERGED** into `integration/lab09`)
- **Phase 2 branch:** `lab09/simble2k-verification-phase2` → PR into `integration/lab09`
- **Base `main` SHA:** `0955e43866a355f223413552104dab0a8bcae812`
- **Verified `integration/lab09` SHA:** `37851b5f92509448e366a59b0eac84769386a4ed`
- **Lab 09 starter SHA:** `CSC10014-at-fit-hcmus/public_materials@584e2d8bcbc882eaf462c623fdd31f356560af4d` (`lab09/`)
- **Reviewer:** Dương (`baoduong2342007`) · **Bảo reviews:** Minh (`luongnhatinh`, see [review-minh.md](review-minh.md))

---

## 1. Completed Items (Phase 1 & Phase 2A–2B)

- **Docker pre-flight & personal D1–D4 warm-up:** Verified Docker `29.10.1` / Compose `v5.8.1`, `docker run --rm hello-world`, dual-container `hello-api:1.0` (`8000` & `8001` returning HTTP `200`), and `hello-api:1.1` layer-cache hit/invalidation experiments from an external scratch copy. See [warmup.md](warmup.md), [warmup-output.txt](warmup-output.txt), and [hello-lan.png](hello-lan.png).
- **Operational Runbook ([docs/runbook.md](../../runbook.md)):** Documented Docker Compose & non-Docker startup, `/health` + `docker compose ps` checks, SQLite volume persistence across `down` → `up -d`, troubleshooting table (wrong port, wrong `ASSISTANT_API_URL`, non-root `/data` volume permission errors, missing KB, 500/401 errors), immutable image-tag + `git revert` rollback procedures, and secrets hygiene.
- **Peer Review of Minh ([review-minh.md](review-minh.md)):** Verified `.github/workflows/ci.yml` and `scripts/check_lab9.py` from [PR #73](https://github.com/baoduong2342007/assistant_core_lab/pull/73) (`17701d3`) — all 9 checklist items **PASS**, GitHub approval submitted (`APPROVED`).
- **Independent Clean-Clone Verification ([lab09/worksheets/deployment_evidence.md](../../../lab09/worksheets/deployment_evidence.md)):**
  - Fresh `git clone` of `integration/lab09@37851b5f92509448e366a59b0eac84769386a4ed`.
  - `python scripts/check_lab9.py`: **`19 OK, 0 to fix`** (`exit=0`).
  - `docker compose config --quiet` (`exit=0`), `docker compose -p lab09-simble2k-verify up --build -d` built `study-assistant-api:0.9` and `study-assistant-ui:0.9`; `docker compose ps` showed `api` `healthy` (`8000`) and `ui` `Up` (`8501`); `GET /health` returned HTTP `200` `{"status":"ok","version":"1.0.0"}`.
  - UI chat (`http://127.0.0.1:8501`): asked `Tuition for 18 credits and 2 retake` → received `Your tuition is 9,450,000 VND.` → clicked `👍 Helpful` → `"Thanks for your feedback!"` ([ui-chat-feedback.png](ui-chat-feedback.png)).
  - SQLite persistence proof ([clean-clone-output.txt](clean-clone-output.txt)): `GET /v1/feedback` (`X-API-Key: <REDACTED>`) returned `request_id: "e96bd57c65fd"` both **before** and **after** `docker compose down` → `docker compose up -d` (without `-v`), confirming persistence on `assistant-data:/data`.
  - GitHub Actions CI ([ci-green.png](ci-green.png)): [CI #48934907867](https://github.com/baoduong2342007/assistant_core_lab/actions/runs/48934907867) (`test-and-lint 3.10/3.12`, `test`, `docker`) and [Foundation #48934907895](https://github.com/baoduong2342007/assistant_core_lab/actions/runs/48934907895) all green on `37851b5`.
- **H2 Reading Reflection ([reading.md](reading.md)):** Strictly **2 sentences** on Twelve-Factor App Factor X (Dev/prod parity).
- **Part F Briefing & H1 Coordination Prep:** [part-f-brief.md](part-f-brief.md) and [h1-coordination.md](h1-coordination.md).

---

## 2. Remaining Items

- **H1 Failed Release Simulation (`lab09/simble2k-h1`):** Running next on separate practice PR `lab09/simble2k-h1` → `integration/lab09` (`docs/lab9/simble2k/failed_release.md`).
- **Final Pre-Tag Release Verification (`main` → `v0.9-deploy`):** Re-verify clean clone & `0 to fix` on the final `main` SHA once Dương merges PR #69 and enables required checks `test` + `docker`.

---

## 3. AI Use Note

Used Antigravity (Gemini) to run the fresh clean-clone Docker Compose verification, capture live browser screenshots of the Streamlit UI and GitHub Actions CI run, cross-check Minh's merged CI/checker workflow, and populate the deployment evidence worksheet. All outputs, `request_id` values, and screenshots come directly from live execution with all secrets redacted.
