# Lab 09 · Part F Briefing Notes (`simble2k`)

**Time slot:** `02:50–03:10` (Lab 09 Part F)  
**Presenter:** Phạm Quốc Bảo (`simble2k`)  
**Reference:** [docs/runbook.md](../../runbook.md) · [lab09/worksheets/deployment_evidence.md](../../../lab09/worksheets/deployment_evidence.md)

---

## 1. Checking Stack Status & `/health`
1. Run `docker compose ps` — confirm `api` is `Up ... (healthy)` (Docker healthcheck passes) and `ui` is `Up` (`running`) only after `api` becomes healthy (`depends_on: condition: service_healthy`).
2. Probe `curl -fsS http://127.0.0.1:8000/health` — expect HTTP `200` with `{"status":"ok","version":"1.0.0"}`.
3. Mention key diagnostics if unhealthy:
   - Port collision on `8000` / `8501` (stop leftover warm-up containers).
   - Wrong internal URL (`ASSISTANT_API_URL` must be `http://api:8000`, never `localhost`, inside the `ui` container).
   - Non-root write permissions on `/data` for SQLite.

## 2. Proving SQLite Volume Persistence (`assistant-data:/data`)
1. Chat via Streamlit UI (`http://127.0.0.1:8501`) and click **👍 Helpful** to persist a feedback row tied to `request_id`.
2. Stop and restart the stack **without `-v`**:
   ```sh
   docker compose down
   docker compose up -d
   ```
3. Query `GET http://127.0.0.1:8000/v1/feedback` with `-H "X-API-Key: <local-admin-key>"` (redacted in demos/screenshots) and show that the previous `request_id` is still stored in `/data/assistant.db`.
4. Contrast `docker compose down` (preserves named volume) vs `docker compose down -v` (destroys volume).

## 3. Rollback Strategy
1. **Fast runtime rollback:** Keep immutable tags per release/SHA (`study-assistant-api:0.9` / `${GITHUB_SHA}`). If a new image fails `/health` or breaks a flow, switch back to the previous known-good image tag and run `docker compose up -d --no-build`, then re-verify `/health` and `/v1/feedback`.
2. **Source-controlled rollback:** Run `git revert <bad-sha>` on a branch, wait for green `test` + `docker` CI checks on the PR, merge to `main`, and redeploy.
3. **Branch protection guard:** With `test` and `docker` set as required checks on `main`, broken tests or failing Docker `/health` smoke tests are blocked before merge.
