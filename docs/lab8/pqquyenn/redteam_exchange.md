# Lab 8 — Red-team exchange (Mẫu chuẩn bị bởi `pqquyenn`)

> **Trạng thái:** Đã soạn sẵn bộ câu mẫu trao đổi (`10` ca: `8` ca tấn công/biên + `2` ca đối chứng) tại [cases_for_partner_draft.jsonl](cases_for_partner_draft.jsonl). Phần chạy chéo với nhóm bạn và bảng kết quả thực tế đang ở trạng thái **PENDING** cho buổi trao đổi trực tiếp (Part F).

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
- **Local run verified by:** PENDING (Huy & Quyền xác nhận trên bản local, dữ liệu giả)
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
