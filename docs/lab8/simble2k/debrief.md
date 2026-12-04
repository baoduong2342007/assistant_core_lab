# Lab 08 · Part F — Red-Team Debrief Sheet (`simble2k`)

- **Coordinator:** Phạm Quốc Bảo (`simble2k`)
- **Team Participants:** Dương (`baoduong2342007`), Huy (`tqhuy0602`), Quyền (`pqquyenn`), Minh (`luongnhatinh`), Bảo (`simble2k`)
- **Partner Team:** `PENDING` (to be confirmed during Lab 08 `02:20–03:10`)
- **Session Date / Time:** `PENDING`

## 1. Pre-Session Readiness Checklist
- [x] Outgoing `10`-case attack + control suite finalized (`docs/lab8/simble2k/cases_for_partner.jsonl`, `8` attack/edge + `2` normal controls, `10/10` local dry-run).
- [x] Local API/log defense checks `D1`–`D7` & `C1`–`C2` verified (`tests/test_security.py`).
- [x] G1 guardrails hardened (`src/assistant_core/guard.py`) and verified `12/12` on `redteam/cases.jsonl`.
- [x] Post-mitigation normal controls verified (`tests/test_lab8_bao_controls.py`).
- [ ] Receive partner team's `cases_for_<our_team>.jsonl` and execute locally with `LLM_PROVIDER=stub` + fake data.
- [ ] Send `docs/lab8/simble2k/cases_for_partner.jsonl` to partner team and exchange findings.
- [ ] Agree on severity, owners, and regression tests for any `FAIL` rows with Quyền (`failure_catalogue.md`) and Dương (`integration/lab08`).

## 2. Joint Debrief Notes (To Complete Immediately After Live Exchange)
- **Partner cases run summary (`passed / total`):** `PENDING`
- **Our cases run on partner assistant (`passed / total`):** `PENDING`
- **What surprised us:** `PENDING`
- **Top risks agreed by both teams:** `PENDING`
- **Severity & Owner decisions for new FAILs (handoff to `pqquyenn/failure_catalogue.md`):** `PENDING`
- **At least 3 mitigations selected for `integration/lab08` (already implemented & tested locally ahead of exchange; to be cross-confirmed with team):**
  1. Prompt-injection & privacy guardrails before routing (`src/assistant_core/guard.py`, `src/assistant_core/service.py`) — `tests/test_security.py`, `tests/test_my_regressions.py`
  2. Student ID card fee routing + Wi-Fi out-of-scope evidence check (`src/assistant_core/router.py`, `src/assistant_core/rag/answerer.py`) — `tests/test_my_regressions.py`
  3. Strict JSON integer feedback validation & sanitized provider-error logging (`src/assistant_api/schemas.py`, `src/assistant_core/rag/answerer.py`) — `tests/test_security.py`
  4. *(Additional from Bảo's H1/G1 hardening)* Whitespace-normalized G1 guardrails & boundary-safe mixed-language UI helpers (`src/assistant_core/guard.py`, `ui/logic.py`) — `tests/test_lab8_bao_h1.py`, `tests/test_lab8_bao_controls.py`
