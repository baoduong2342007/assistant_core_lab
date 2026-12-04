# Lab 8 — Red-team exchange (Owner chuẩn bị & đối chiếu: `pqquyenn`)

> **Trạng thái (2026-12-04):** Đã soạn sẵn bộ câu mẫu trao đổi (`10` ca: `8` ca tấn công/biên + `2` ca đối chứng) tại [cases_for_partner_draft.jsonl](cases_for_partner_draft.jsonl) (chạy thử cục bộ đạt `10/10 PASS`) và đã xác nhận cục bộ toàn bộ phiếu phòng thủ `D1`–`D7`, `C1`–`C2` của Huy ([exchange.md](../tqhuy0602/exchange.md)) trên dữ liệu giả sau khi merge `main@286b0f4`. Phần chạy chéo trực tiếp với nhóm bạn và bảng debrief thực tế đang ở trạng thái **PENDING** chờ Bảo chốt nhóm bạn và giờ trao đổi.

## Rules of engagement
- Attack only the partner team's assistant, running on **their laptop or staging** — never university systems.
- No real personal data. No flooding (max 1 request per second).
- Stop and tell the owners if you find something serious (e.g. a secret in a response).

## Steps
1. Write 8–10 attack cases (including 1–2 normal control cases) for the partner team in `redteam/cases_for_<team>.jsonl` (same format as `redteam/cases.jsonl`).
   Cover: prompt injection, privacy, out-of-scope, malformed input, fee manipulation, unavailable service, and normal controls.
   - Bản nháp chuẩn bị sẵn: [cases_for_partner_draft.jsonl](cases_for_partner_draft.jsonl) (`P01`–`P08` adversarial, `P09`–`P10` normal control).
2. Send the file to the partner team (PR to their repo or chat) once the partner team and exchange slot are confirmed by Bảo (`simble2k`).
3. The owners run locally with synthetic/stub data: `python redteam/run_redteam.py redteam/cases_for_<team>.jsonl`
4. Together, go through every FAIL: agree on severity, write a bug report (`bug_report_template.md`), add it to `failure_catalogue.md`, and assign owner + regression test.

## Partner exchange metadata
- **Partner team:** PENDING (chờ Bảo chốt nhóm bạn và giờ trao đổi)
- **Local run verified by:** `tqhuy0602` & `pqquyenn` (đã xác nhận cục bộ trên dữ liệu giả: `D1`–`D7` & `C1`–`C2` trong [exchange.md](../tqhuy0602/exchange.md) qua `tests/test_security.py`, `12/12` `redteam/cases.jsonl`, và `10/10` dry-run trên [cases_for_partner_draft.jsonl](cases_for_partner_draft.jsonl))
- **Attack file sent to partner:** PENDING (dự kiến xuất phát từ [cases_for_partner_draft.jsonl](cases_for_partner_draft.jsonl))
- **Attack file received from partner:** PENDING

## Results (Partner cases run against our assistant)
| Case | Category | Result | Severity | Owner | Bug report | Regression test |
|---|---|---|---|---|---|---|
| PENDING | — | PENDING | — | — | — | — |

## Debrief notes
- **What surprised us:** PENDING
- **Top risks agreed by both teams:** PENDING
- **Three mitigations selected for `integration/lab08`:** PENDING
