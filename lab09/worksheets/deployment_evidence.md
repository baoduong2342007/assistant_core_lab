# Lab 9 — deployment evidence

- **Repository:** `baoduong2342007/assistant_core_lab`
- **Verifier:** Phạm Quốc Bảo (`simble2k`)
- **Base `main` SHA:** `0955e43866a355f223413552104dab0a8bcae812`
- **Starter reference:** `CSC10014-at-fit-hcmus/public_materials@584e2d8bcbc882eaf462c623fdd31f356560af4d` (`lab09/worksheets/deployment_evidence.md`)
- **Verification environment (Phase 1 pre-flight):** Windows 11 + Docker Desktop (`Docker version 29.10.1, build c48360f`, `Docker Compose version v5.8.1`, Server `29.10.1 linux/x86_64`)
- **Verified integration SHA:** `PENDING — awaiting Huy (Dockerfile), Quyền (Compose/UI), and Minh (CI/checker) PRs on integration/lab09`
- **Verified release `main` SHA (for `v0.9-deploy`):** `PENDING — awaiting merge of PR #69 to main`

| Item | Evidence (link / screenshot / command output) |
|---|---|
| `docker compose up --build` works on a teammate's laptop | `PENDING (Phase 2)` — Will run from a fresh clean clone on `simble2k`'s machine using `.env` from `.env.example` (`LLM_PROVIDER=stub`) once Quyền's Compose & Huy's API Dockerfile are available on `integration/lab09`. Local Docker engine pre-flight (`hello-world` + D1–D4) verified in [docs/lab9/simble2k/warmup.md](../../docs/lab9/simble2k/warmup.md). |
| `docker compose ps` shows api healthy | `PENDING (Phase 2)` — Will record `docker compose ps` (`api` = `healthy`, `ui` = `running`) and `GET /health` (`{"status":"ok","version":"1.0.0"}`) output/screenshot here. |
| UI answers a question inside containers | `PENDING (Phase 2)` — Will capture Streamlit UI (`http://localhost:8501`) answer, feedback submission (`request_id`), and `GET /v1/feedback` persistence proof after `docker compose down` → `docker compose up -d`. |
| CI green on the last PR | `PENDING (Phase 2)` — Will record GitHub Actions run URL, `test` + `docker` green Checks screenshot, and `python scripts/check_lab9.py` (`0 to fix`) output on the integration PR (#69) and release `main` SHA. |
| image tags used for this release (e.g. 0.9) | `PENDING (Phase 2)` — Planned release git tag `v0.9-deploy` and immutable CI/release image tags (`<github.sha>` / `0.9`) to be filled after final build & tag confirmation. |
| where the secrets live (not in the repo!) | Local runtime secrets (`API_ADMIN_KEY`, `SESSION_SALT`, optional `LLM_API_KEY`) live exclusively in an untracked local `.env` file excluded by both `.gitignore` and `.dockerignore` (`.env.example` contains placeholders only). CI runs with `LLM_PROVIDER=stub` and uses GitHub **Actions secrets** if any credential is ever required. All keys are redacted from screenshots and terminal captures. See [docs/runbook.md](../../docs/runbook.md#6-secrets-policy). |
| (if deployed) public / staging URL | `N/A` — Optional staging bonus not enabled (will be updated with verified `/health` and UI staging URL only if the team opts into the staging bonus). |

---

## Phase 2 Independent Verification Log (Clean Clone)

> To be populated verbatim (with all secrets redacted) during Phase 2 clean-clone verification on the handed-over integration SHA and re-confirmed on the final `main` SHA before tagging `v0.9-deploy`.

- **Clean clone SHA (integration):** `PENDING`
- **Clean clone SHA (`main` pre-tag):** `PENDING`
- **Redacted `.env` settings used:** `LLM_PROVIDER=stub`, `ASSISTANT_DATA_DIR=data`, `KB_DIR=data/kb`, `DATABASE_URL=sqlite:////data/assistant.db`, `API_ADMIN_KEY=<REDACTED>`, `SESSION_SALT=<REDACTED>`
- **Demo question asked in UI:** `PENDING`
- **Recorded `request_id`:** `PENDING`
- **Pre-restart `GET /v1/feedback` check:** `PENDING`
- **Post-restart (`docker compose down` → `docker compose up -d`) `GET /v1/feedback` check:** `PENDING`
- **Defects reported to owners (if any):** `None yet`
