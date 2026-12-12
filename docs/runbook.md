# Runbook — FIT Study Assistant

Operational runbook for starting, verifying, troubleshooting, releasing, and rolling back the FIT Study Assistant (`assistant_api` + Streamlit `ui`).

---

## 1. Start (Local, with Docker Compose)

```sh
# 1. Create a local .env from the template (edit values; never commit .env)
cp .env.example .env

# 2. Validate the Compose specification before building
docker compose config --quiet

# 3. Build images and start API + UI (API: http://localhost:8000, UI: http://localhost:8501)
docker compose up --build

# Or run detached in the background:
docker compose up --build -d

# 4. Inspect running containers and follow logs
docker compose ps
docker compose logs -f api
docker compose logs -f ui

# 5. Stop containers while KEEPING the SQLite named volume (assistant-data)
docker compose down
```

### Recommended local demo `.env` settings (Compose)
- `LLM_PROVIDER=stub` (offline deterministic mode; no external LLM key required)
- `ASSISTANT_DATA_DIR=data` and `KB_DIR=data/kb`
- `DATABASE_URL=sqlite:////data/assistant.db` (four slashes = absolute container path `/data/assistant.db` on the `assistant-data:/data` volume)
- `API_ADMIN_KEY=<local-demo-admin-key>` (replace placeholder locally; never commit or show in screenshots)
- `SESSION_SALT=<local-private-salt>`

> **Warning — do NOT run `docker compose down -v` unless you intentionally want to wipe SQLite data.**
> Plain `docker compose down` stops and removes containers while preserving the `assistant-data` named volume. Passing `-v` deletes the volume and erases stored sessions, interactions, and feedback.

> **Shared-machine tip:** If multiple teammates test on the same host, run with an isolated Compose project name and free host ports (e.g., `docker compose -p lab09-simble2k up --build`).

---

## 2. Start (Without Docker)

```sh
pip install -r requirements.txt && pip install -e .

# Terminal 1 — FastAPI backend (port 8000)
uvicorn assistant_api.main:create_app --factory --host 127.0.0.1 --port 8000

# Terminal 2 — Streamlit UI (port 8501)
# Linux / macOS:
ASSISTANT_API_URL=http://127.0.0.1:8000 python -m streamlit run ui/app.py
# PowerShell:
# $env:ASSISTANT_API_URL="http://127.0.0.1:8000"; python -m streamlit run ui/app.py
```

---

## 3. Health, Status & SQLite Volume Verification

| Check | Command | Healthy Result |
|---|---|---|
| API alive | `curl -fsS http://127.0.0.1:8000/health` (PowerShell: `curl.exe -fsS http://127.0.0.1:8000/health`) | HTTP `200`, `{"status":"ok","version":"1.0.0"}` |
| API OpenAPI docs | Open `http://127.0.0.1:8000/docs` | Swagger UI loads cleanly |
| Containers & healthcheck | `docker compose ps` | `api` status is `Up ... (healthy)`, `ui` is `Up` (`running`) |
| UI reachable | Open `http://127.0.0.1:8501` | `🎓 FIT Study Assistant` loads with no offline banner |
| Admin feedback read | `curl -fsS -H "X-API-Key: <local-key>" http://127.0.0.1:8000/v1/feedback` | HTTP `200`, JSON array of feedback records (`X-Admin-Key` also accepted) |

### Verifying SQLite Persistence Across Restart
1. Start the stack (`docker compose up --build -d`) and confirm `docker compose ps` reports `api` as `healthy`.
2. Open `http://127.0.0.1:8501`, ask a demo question (e.g., *"How much is 1 credit?"* or *"Where is the Training Office?"*), and click **👍 Helpful** (or submit via `POST /v1/chat` + `POST /v1/feedback`) — note the `request_id`.
3. Confirm the record exists via `GET /v1/feedback` with `X-API-Key: <local-admin-key>`.
4. Restart the stack **without** `-v`:
   ```sh
   docker compose down
   docker compose up -d
   ```
5. Re-run `GET /v1/feedback` with the same local admin key and verify the previous `request_id` is still present on the `assistant-data:/data` volume.

---

## 4. Common Problems & Diagnostics

| Symptom | Likely Cause | How to Detect & Fix |
|---|---|---|
| `Bind for 0.0.0.0:8000 failed` / `port is already allocated` / `address already in use` | **Wrong or occupied host port** (e.g., leftover `hello-api` warm-up container or local `uvicorn` on `8000`, or another Streamlit on `8501`) | Run `docker ps` to find and stop conflicting containers (`docker stop <name>`), or check host listeners (`netstat -ano \| findstr :8000` on Windows / `lsof -i :8000` on macOS/Linux). Verify `compose.yaml` maps `8000:8000` for `api` and `8501:8501` for `ui`. |
| UI displays `"The assistant is offline..."` or `"Cannot reach the assistant backend"` | **Wrong internal URL** (`ASSISTANT_API_URL` still points to `http://127.0.0.1:8000` or `localhost` inside the UI container) or `api` is not yet healthy | Check `docker compose ps` (`api` must be `healthy`) and inspect `docker compose exec ui env \| grep ASSISTANT_API_URL`. In Compose, `ui` MUST use `ASSISTANT_API_URL=http://api:8000` (Docker Compose service DNS name) and `depends_on: api: condition: service_healthy`. |
| UI displays `"The assistant connection is not configured correctly"` | Malformed `ASSISTANT_API_URL` (missing scheme, invalid port, or extra query/fragment rejected by `ui/api_client.py`) | Fix `ASSISTANT_API_URL=http://api:8000` in `compose.yaml` and restart `ui`. |
| `sqlite3.OperationalError: unable to open database file` or `attempt to write a readonly database` in `api` logs | **Volume write-permission error** or malformed SQLite path (`/data` not writable by non-root `USER`, or `DATABASE_URL` uses 3 slashes instead of 4) | Check `docker compose logs api`, confirm `DATABASE_URL=sqlite:////data/assistant.db` and `volumes: assistant-data:/data`. Verify container user ownership with `docker compose exec api id` and `docker compose exec api ls -ld /data`; ensure `Dockerfile` creates `/data` and `chown`s it to the non-root user. |
| Every answer is fallback / `"I don't know"` | Knowledge base files not packaged in the API image or wrong `KB_DIR` | Verify `Dockerfile` copies `data/` (`COPY data/ data/`) and check `docker compose exec api ls data/kb`. Confirm `ASSISTANT_DATA_DIR=data` and `KB_DIR=data/kb` in `.env`. |
| HTTP `500` on `/v1/chat` | Invalid `.env` value or provider misconfiguration | Inspect `docker compose logs api`; compare `.env` line-by-line with `.env.example` and verify `LLM_PROVIDER=stub` for offline verification. |
| HTTP `401 Unauthorized` on `/v1/feedback` or `/v1/stats` | Missing or mismatched `X-API-Key` / `X-Admin-Key` header | Confirm `API_ADMIN_KEY` is non-empty in `.env` and pass the exact value in `-H "X-API-Key: <key>"` (never echo real keys into committed logs). |

---

## 5. Release and Rollback

### Release Procedure
1. Merge changes to `main` **only** when all required GitHub Actions checks (`test`, `docker`, and Foundation checks) are green and `python scripts/check_lab9.py` reports `0 to fix`.
2. Run final independent verification on the exact `main` commit (`docker compose up --build`, `/health`, UI chat, feedback persistence across restart).
3. Tag the verified release commit on `main`:
   ```sh
   git tag -a v0.9-deploy -m "Lab 9 verified deployment release"
   git push origin v0.9-deploy
   ```
4. Build and tag immutable release images with the release version or Git SHA:
   ```sh
   docker build -t study-assistant-api:0.9 .
   docker build -f Dockerfile.ui -t study-assistant-ui:0.9 .
   ```

### Rollback Procedure

#### Option A — Fast Runtime Rollback to a Known-Good Image Tag
Use when a newly deployed image fails `/health` or introduces a runtime regression:
1. Identify the last known-good image tag (e.g., `study-assistant-api:0.8` or a previous green `${GITHUB_SHA}` tag via `docker images`).
2. Update the image tag reference in your deployment override / `compose.yaml` (or run the previous tag directly) and restart without rebuilding:
   ```sh
   docker compose up -d --no-build
   ```
3. Verify recovery immediately:
   ```sh
   docker compose ps
   curl -fsS http://127.0.0.1:8000/health
   ```
4. Confirm existing SQLite records on `assistant-data:/data` remain intact (`GET /v1/feedback` with admin key).

#### Option B — Source-Controlled Rollback via Git Revert
Use to keep `main` clean and auditable:
1. Revert the offending commit on a new branch:
   ```sh
   git revert <bad-commit-sha>
   ```
2. Open a PR to `main`, wait for `test` and `docker` CI checks to pass green, and merge.
3. Rebuild and redeploy from the reverted green `main` commit.

---

## 6. Secrets Policy

- **Local runtime:** Store local credentials (`API_ADMIN_KEY`, `SESSION_SALT`, optional `LLM_API_KEY`) only in `.env` on the machine running the service. `.env` is excluded by both `.gitignore` and `.dockerignore`.
- **CI / GitHub Actions:** Store any required credentials in GitHub **Actions secrets**; CI smoke tests run with `LLM_PROVIDER=stub` so no real LLM keys are needed.
- **Evidence & Logs:** Never bake secrets into a `Dockerfile`, commit `.env`, print raw secret values in terminal logs, or expose them in screenshots. Always redact keys before publishing verification evidence.
