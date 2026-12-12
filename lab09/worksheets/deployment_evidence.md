# Lab 9 — deployment evidence

- **Repository:** `baoduong2342007/assistant_core_lab`
- **Verifier:** Phạm Quốc Bảo (`simble2k`)
- **Base `main` SHA:** `0955e43866a355f223413552104dab0a8bcae812`
- **Starter reference:** `CSC10014-at-fit-hcmus/public_materials@584e2d8bcbc882eaf462c623fdd31f356560af4d` (`lab09/worksheets/deployment_evidence.md`)
- **Verification environment:** Windows 11 + Docker Desktop (`Docker version 29.10.1, build c48360f`, `Docker Compose version v5.8.1`, Server `29.10.1 linux/x86_64`)
- **Verified integration SHA (`integration/lab09` / PR #69):** `37851b5f92509448e366a59b0eac84769386a4ed` (includes merged PR #70, #71, #72, #73, #74)
- **Verified release `main` SHA (for `v0.9-deploy`):** `PENDING — awaiting merge of PR #69 to main`

| Item | Evidence (link / screenshot / command output) |
|---|---|
| `docker compose up --build` works on a teammate's laptop | **PASS** — Verified from a fresh clean clone of `integration/lab09@37851b5` on `simble2k`'s laptop (`cp .env.example .env` with `LLM_PROVIDER=stub` and local-only redacted keys). `docker compose config --quiet` exited `0`; `docker compose -p lab09-simble2k-verify up --build -d` built `study-assistant-api:0.9` and `study-assistant-ui:0.9` cleanly (`exit=0`) and waited for `api` `Healthy` before starting `ui`. Full redacted log: [docs/lab9/simble2k/clean-clone-output.txt](../../docs/lab9/simble2k/clean-clone-output.txt). Personal D1–D4 warm-up: [docs/lab9/simble2k/warmup.md](../../docs/lab9/simble2k/warmup.md) · [hello-lan.png](../../docs/lab9/simble2k/hello-lan.png). |
| `docker compose ps` shows api healthy | **PASS** — `lab09-simble2k-verify-api-1` (`study-assistant-api:0.9`) reported `Up ... (healthy)` on `0.0.0.0:8000->8000/tcp`; `lab09-simble2k-verify-ui-1` (`study-assistant-ui:0.9`) reported `Up` on `0.0.0.0:8501->8501/tcp`. `curl.exe -i -sS http://127.0.0.1:8000/health` returned `HTTP/1.1 200 OK` with `{"status":"ok","version":"1.0.0"}` both before and after restart. See [clean-clone-output.txt](../../docs/lab9/simble2k/clean-clone-output.txt). |
| UI answers a question inside containers | **PASS** — Opened `http://127.0.0.1:8501`, asked `Tuition for 18 credits and 2 retake` → received `Your tuition is 9,450,000 VND.`, clicked `👍 Helpful` → `"Thanks for your feedback!"` (screenshot: [docs/lab9/simble2k/ui-chat-feedback.png](../../docs/lab9/simble2k/ui-chat-feedback.png)). Verified `GET /v1/feedback` returned `request_id: "e96bd57c65fd"` (`rating: 1`, `id: 1`) **before** restart, ran `docker compose down` → `docker compose up -d` (without `-v`), and confirmed `GET /v1/feedback` still returned `request_id: "e96bd57c65fd"` and `GET /v1/stats` returned `[{"intent":"fee","requests":1,"avg_latency_ms":2.7,"unresolved":0}]` on named volume `lab09-simble2k-verify_assistant-data` (`/data/assistant.db`). |
| CI green on the last PR | **PASS** — On [PR #69](https://github.com/baoduong2342007/assistant_core_lab/pull/69) (`integration/lab09@37851b5`): [CI run #48934907867](https://github.com/baoduong2342007/assistant_core_lab/actions/runs/48934907867) passed green across all jobs (`test-and-lint (3.10)`, `test-and-lint (3.12)`, `test`, `docker`) and [Foundation run #48934907895](https://github.com/baoduong2342007/assistant_core_lab/actions/runs/48934907895) passed green (`3.10` & `3.12`). Local self-check `python scripts/check_lab9.py` on clean clone reported **`19 OK, 0 to fix`** (`exit=0`). Screenshot: [docs/lab9/simble2k/ci-green.png](../../docs/lab9/simble2k/ci-green.png). |
| image tags used for this release (e.g. 0.9) | Compose tags: `study-assistant-api:0.9` and `study-assistant-ui:0.9`; CI per-commit tags: `study-assistant-api:37851b5f92509448e366a59b0eac84769386a4ed` and `study-assistant-ui:37851b5f92509448e366a59b0eac84769386a4ed`; target Git release tag after merge to `main`: `v0.9-deploy`. |
| where the secrets live (not in the repo!) | Local runtime secrets (`API_ADMIN_KEY`, `SESSION_SALT`, optional `LLM_API_KEY`) live exclusively in an untracked local `.env` file excluded by both `.gitignore` and `.dockerignore` (`.env.example` contains placeholders only). CI runs with `LLM_PROVIDER=stub` and uses GitHub **Actions secrets** if any credential is ever required. All keys are redacted from screenshots and terminal captures. See [docs/runbook.md](../../docs/runbook.md#6-secrets-policy). |
| (if deployed) public / staging URL | `N/A` — Optional staging bonus not enabled. |

---

## Phase 2 Independent Verification Log (Clean Clone)

- **Clean clone SHA (integration):** `37851b5f92509448e366a59b0eac84769386a4ed` (`integration/lab09`)
- **Clean clone SHA (`main` pre-tag):** `PENDING — will re-verify immediately after PR #69 merges to main`
- **Checker result (`python scripts/check_lab9.py`):** `19 OK, 0 to fix` (`exit=0`)
- **Redacted `.env` settings used:** `LLM_PROVIDER=stub`, `ASSISTANT_DATA_DIR=data`, `KB_DIR=data/kb`, `DATABASE_URL=sqlite:////data/assistant.db` (overridden by `compose.yaml` on `assistant-data:/data`), `API_ADMIN_KEY=<REDACTED>`, `SESSION_SALT=<REDACTED>`
- **Demo question asked in UI (`http://127.0.0.1:8501`):** `Tuition for 18 credits and 2 retake` → `Your tuition is 9,450,000 VND.` → clicked `👍 Helpful` → `"Thanks for your feedback!"`
- **Recorded `request_id`:** `e96bd57c65fd`
- **Pre-restart `GET /v1/feedback` check (`X-API-Key: <REDACTED>`):** `[{"request_id":"e96bd57c65fd","rating":1,"comment":null,"id":1,"created_at":"2026-12-12T05:19:44.956288"}]`
- **Post-restart (`docker compose down` → `docker compose up -d`, without `-v`) `GET /v1/feedback` check:** `[{"request_id":"e96bd57c65fd","rating":1,"comment":null,"id":1,"created_at":"2026-12-12T05:19:44.956288"}]` (identical record persisted on named volume `lab09-simble2k-verify_assistant-data`)
- **Defects reported to owners:** `None — all checks passed cleanly on 37851b5`
