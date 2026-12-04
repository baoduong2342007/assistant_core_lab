# AI Use Disclosure Log

## 2026-12-04 — Bảo (`simble2k`), Lab 08 warm-up, G1 guard hardening, normal controls, Lab 07 regressions, H1 audit (`ui/logic.py`), Part F prep & review

At Bảo's request, Antigravity AI read `PLAN_TUAN8.md` and synchronized branch `lab08/simble2k` from `origin/main@a69cc30` (after PR #64, PR #65, and PR #67) to complete Bảo's Lab 08 deliverables:
- **Warm-up A–C:** Reproduced `3 failed, 4 passed` and a `pdb` debugging session on the seeded starter `grades_utils.py`, and verified `7 passed` on repo `practice/test_grades_utils.py` from both repo root and `practice/` (`docs/lab8/simble2k/warmup-red.txt`, `warmup-debugger.txt`, `warmup-green.txt`).
- **Part D (`guard.py` G1 owner & post-integration normal controls):** Hardened `src/assistant_core/guard.py` with `_normalize_text()` (`str` type check + whitespace collapsing across line breaks) and additional non-false-positive injection patterns, extended `tests/test_security.py`, created `tests/test_lab8_bao_controls.py` covering 10 non-false-positive queries and end-to-end `/v1/chat`, degraded fallback, and `/v1/feedback` happy paths, and verified `12/12 PASS` on `redteam/run_redteam.py` (versus `10/12` baseline on `4a5958b`).
- **Part E (Lab 07 observations -> regression tests):** Added 3 regression tests (`test_bao_obs1..3`) in `tests/test_my_regressions.py` from Hà's Lab 07 usability test observations (`docs/lab7/simble2k/user_test_observations.md`), verified RED (`3 failed`) on `efde1b0` and GREEN (`3 passed`) on `lab08/simble2k`.
- **H1 AI-function audit (`has_mixed_or_shorthand` & `suggest_english_queries` in `ui/logic.py`, originally AI-assisted in `c655f34`):** Added 19 cases across 6 tests in `tests/test_lab8_bao_h1.py` covering empty/whitespace, `"0"`, 120k-char inputs, Vietnamese/shorthand, wrong types, Unicode punctuation, and substring false positives (`12 failed, 7 passed` -> `19 passed`). Fixed `ui/logic.py` to enforce `str` type checks, restrict non-ASCII check to alphabetic characters, use word boundaries in `_SUGGESTION_RULES`, and stop `"tín chỉ"`/`"credits"` from mis-suggesting thesis on tuition queries. Details: [h1_ai_function_audit.md](lab8/simble2k/h1_ai_function_audit.md).
- **Part F, H2 & Review:** Prepared `docs/lab8/simble2k/cases_for_partner.jsonl` (10/10 stub dry-run), `redteam_exchange_report.md`, `debrief.md` (with live partner-team exchange strictly `PENDING`), and `review-minh.md` (peer review of Minh's PR #64). After Bảo completed reading the H2 materials, drafted the two-sentence reflection in `docs/lab8/simble2k/reading.md` at Bảo's request.

## 2026-12-04 — Quyền (`pqquyenn`), merge `main@bbbce1f` & update Lab 08 failure catalogue

At Quyền's request, Antigravity AI synchronized branch `lab08/pqquyenn` with `origin/main@bbbce1f` (containing Huy's merged PR #65 and Minh's merged PR #64), resolved overlapping file conflicts while retaining all merged security/regression fixes and tests (`guard.py`, `service.py`, `rag/answerer.py`, `router.py`, `practice/grades_utils.py`, `practice/test_grades_utils.py`, `tests/test_security.py`, `tests/test_my_regressions.py`), verified Huy's synthetic local defense checks (`D1`–`D7`, `C1`–`C2`), updated `docs/lab8/pqquyenn/failure_catalogue.md` and `redteam_exchange.md` (consolidating all 14 merged/verified findings plus open-PR items from PR #66 while keeping live partner exchange and Bảo's pending work clearly marked `PENDING`), and ran the full local verification suite before opening the GitHub Draft PR.

## 2026-12-04 — Minh (`luongnhatinh`), Lab 08 warm-up, debugger guide, G1, regressions, H1 audit (`route`), & CI

At Minh's request, Antigravity AI read `PLAN_TUAN8.md` and the Lab 08 materials pinned at
`CSC10014-at-fit-hcmus/public_materials@397639e11ac3bb47516d5de8211ccbfb3955794a` on top of
team `main@4a5958b`, and prepared branch `lab08/luongnhatinh` with:
- Warm-up regression tests and fixes for `BUG-1..BUG-3` in `practice/grades_utils.py` and `practice/test_grades_utils.py` (`3 failed, 4 passed` -> `7 passed` from both root and `practice/`), plus `pdb` / `pytest --pdb` breakpoint guide (`docs/lab8/luongnhatinh/debugger_guide.md`) and integration handoff (`docs/lab8/luongnhatinh/warmup_ci_handoff.md`).
- Guardrails `G1` in `src/assistant_core/guard.py` and `src/assistant_core/service.py`, plus `settings` fixture alias in `tests/conftest.py` (`redteam/run_redteam.py` `10/12` -> `12/12`; `tests/test_security.py` `13 passed`).
- Regression tests in `tests/test_my_regressions.py` covering Minh's Week 7 observations: Week 7 UI Vietnamese escalation & `New chat` fix (verified RED on `efde1b0` -> GREEN on `4a5958b`), Week 7 E1 `"student ID card ... fee"` routing bug in `src/assistant_core/router.py`, Week 7 E5 `"campus Wi-Fi password"` false match in `src/assistant_core/rag/answerer.py`, and `"coffee"`/`"feedback"` substring misrouting + `R03` injection refusal.
- **H1 AI-function audit (`route()` in `src/assistant_core/router.py`, originally AI-scaffolded on 2026-10-24):** Added 6 tests (10 cases) in `tests/test_lab8_minh_h1.py` covering empty/whitespace, `"0"`, >50k-char large input, Vietnamese text, wrong types (`None`, `0`, `123`, `list`, `dict`), substring false positives (`"coffee"`, `"feedback"`), and `"student ID card"` paraphrase. Updated `router.py` to raise `TypeError` on non-string input, match `\bstudent(?:\s+id)?\s+card\b`, and match `\b(?:fees?|tuitions?)\b` with word boundaries. Details: [h1_ai_function_audit.md](lab8/luongnhatinh/h1_ai_function_audit.md).
- Updated `.github/workflows/ci.yml` with `redteam/` conflict check, `practice/test_grades_utils.py`, and `python redteam/run_redteam.py`, and drafted H2 reflection in `docs/lab8/luongnhatinh/reading.md` (subsequently read and confirmed by Minh on 2026-12-04).
- Opened Draft PR #64 (`lab08/luongnhatinh` -> `main`; initial CI green 4/4 on Python `3.10` & `3.12`). Live Part F partner-team red-team exchange, Bảo's peer review, Minh's review of Quyền's PR, and LMS submission remain PENDING and are not claimed.

## 2026-12-02 — Quyền (`pqquyenn`), Lab 08 warm-up, G1, regression & H1 audit (`Handbook.search`)

At Quyền's request, Antigravity AI read `PLAN_TUAN8.md` and the Lab 08 materials pinned at
`CSC10014-at-fit-hcmus/public_materials@397639e11ac3bb47516d5de8211ccbfb3955794a` on top of
team `main@4a5958b`, and prepared branch `lab08/pqquyenn` with:
- Warm-up regression tests and fixes for `BUG-1..BUG-3` in `practice/grades_utils.py` and `practice/test_grades_utils.py` (3 failed -> 7 passed).
- Prompt-injection guard `G1` in `src/assistant_core/guard.py` and `src/assistant_core/service.py`, plus `settings` fixture alias in `tests/conftest.py` (red-team 11/12 -> 12/12; `tests/test_security.py` 2 failed -> 13 passed).
- Hardening fixes and regression tests in `tests/test_my_regressions.py` (6 regressions, including Week 7 `efde1b0` RED -> `4a5958b` GREEN and Lab 08 fixes for private email/password/no-RAG requests, duplicate RAG source citations, and `Handbook.search` punctuation).
- **H1 AI-function audit (`Handbook.search` in `src/assistant_core/knowledge.py`, originally AI-scaffolded on 2026-10-24):** Added 10 edge cases across 6 tests in `tests/test_lab8_quyen_h1.py` covering empty input, `"0"`, 20k/50k-token large inputs, Vietnamese text, wrong types (`None`, `int`, `list`, `dict`), and trailing punctuation (`"Can I register my thesis?"`). Fixed the uncovered `AttributeError` on non-string input (now raises `TypeError`) and trailing-punctuation misrouting to `H26-4.2` (now strips edge punctuation cleanly while preserving hyphenated tokens).
- Draft templates for Quyền's integration role (`docs/lab8/pqquyenn/failure_catalogue.md`, `redteam_exchange.md`, `cases_for_partner_draft.jsonl`, `bug_reports/BUG-LAB8-01..03.md`), `tests.txt`, `status.md`, and a two-sentence H2 draft in `docs/lab8/pqquyenn/reading.md`.
- Local verification: 613 pytest passed, 7 practice grades tests, 14 legacy practice tests, 4 Streamlit warm-up tests, 12/12 red-team, 20/20 & 45/45 eval, 15/15 SQL check, Ruff lint/format/BLE passed. Live partner-team red-team exchange, Minh's peer review, Quyền's personal H2 reading confirmation, and LMS submission remain PENDING and are not claimed.

## 2026-11-20 — Huy authorizes H2 submission through PR #55

Huy explicitly instructed “Reflection H2 bạn cứ nộp đi”. Codex submitted the existing
five-line reflection unchanged through PR #55, updated its submission status and
made the PR ready for review. The AI-writing disclosure remains; no independent
personal authorship, reading, peer approval or LMS submission is asserted.

## 2026-11-20 — Trần Quốc Huy, Lab06 settings / adapters / A2

At Huy's request, Codex implemented the remaining Lab06 settings and provider wiring,
HTTP failure handling, strict draft-schema checks, prompt rendering, mock tests and
H1 E26–E30 on main `28729b8`. It also measured the 20/25/45-case tables, verified a
wheel in a clean environment, and prepared Huy's personal evidence and draft PR.
The existing team S1–S3/A1/A2, KB, evaluator and packaging configuration are credited;
an additional solution patch and before/after test log use the pinned original starter
`11d934ccf8de9b0cf057d69afd84f2e2cf343dc9`. The five-line H2 reflection and assisted
review notes were AI-written, with no independent human review or authorship claimed.
Local code validation: 512 pytest passed, 4 mini-search tests, 10 legacy practice
tests, SQL 15/15, Ruff lint/format/BLE, sdist/wheel and offline installed-wheel smoke
passed. Actual Ollama/OpenAI calls, bonus, peer approval, LMS submission and a team
release are not claimed. Details: [Huy Lab06 status](lab6/tqhuy0602/status.md).

## 2026-11-13 — Quyền Lab05 SQL and data analysis

At the user's request, Codex read Plan 05 and the public Lab05 materials pinned at
`d795a1a09f430d83b0c69b45da1689984a1254b5`, implemented Q1–Q15 and F1–F3/H2,
added SQL semantic tests, personal D1–D3/R1–R2 snapshots and a reproducible runner,
and wrote query results, a data-model worksheet and assisted review notes for Huy.
SQL checker: 15/15; full suite: 328 passed; Lab04 practice: 5 passed; personal
D1–D3: 5 passed; personal R1–R2: 4 passed; Ruff lint/format passed. Synthetic seed
created 300 interactions, 96 feedback and 59 sessions. Quyền must review/explain
the work and review notes before submission. No human approval, GitHub PR/CI,
API restart demo on integrated main or LMS submission is claimed. See
[Lab05 evidence](lab5/pqquyenn/status.md).

In accordance with course guidelines and the Git & GitHub tutorial (Chapter 18.11), all AI assistant interactions used for scaffolding, refactoring, and code analysis are recorded below.

## Log Entries

| Date | Member | Purpose | Tool Used | Prompts & Actions | Human Verification & Modifications |
|---|---|---|---|---|---|
| 2026-10-24 | Shared entry imported from PR #1; individual use unconfirmed | Monolith smell identification | Antigravity AI (reported in PR #1) | Analyzed `assistant_monolith.py` for anti-patterns | Each member confirms their own use; Dương used Codex as recorded below |
| 2026-10-24 | Dương (`baoduong2342007`) | Foundation and classroom integration (PR #16) | Codex | Source/baseline verification, integration, CLI validation, tests and docs | 19 added acceptance cases; 90 tests and clean-clone checks passed; runtime base credited to PR #1 |
| 2026-10-24 | Huy (`tqhuy0602`) | Configuration and JSON Logging | Antigravity AI | Scaffolding Pydantic `Settings`, `JsonFormatter` | Implemented `repr=False` on `llm_api_key`, handler deduplication, log level validation |
| 2026-10-24 | Quyền (`pqquyenn`) | Knowledge Loaders | Antigravity AI | Office CSV & Handbook JSON parser classes | Wrapped file/schema errors in `DataError`, implemented case-insensitive matching |
| 2026-10-24 | Minh (`luongnhatinh`) | Deterministic Tools & CI Workflow | Antigravity AI | Parsing regex for credits, GitHub Actions YAML | Added negative number rejection, matrix testing across Python 3.10 and 3.12 |
| 2026-10-24 | Bảo (`simble2k`) | Domain Models & Error Hierarchy | Antigravity AI | Pydantic models and Exception classes | Added `Field(default_factory=list)` to avoid mutable default sharing, whitespace rejection |
| 2026-11-01 | Minh (`luongnhatinh`) | Lab 04 REST API, CI, H1 & Reflection | Antigravity AI | Scaffolding FastAPI routes, Pydantic schemas, sorting offices, unit tests | Verified with pytest, curl script, Swagger /docs, and manual code inspection |

## PR #1 required-check repair — 2026-10-24

Dương used Codex to diagnose missing Foundation check contexts, copy the reviewed foundation workflow, and preserve Ruff default exclusions. Local validation: 71 pytest tests passed; Ruff check/format/BLE and sdist/wheel build passed. Runtime implementation and other members' reports were left unchanged. This is a CI repair, not a complete runtime code review.


2026-10-24 — Bảo used AI assistance to explore the initial implementation of exact rule ID lookup (H1). The AI drafted a naive loop raising a generic Exception on miss. Bảo conducted a code review, rejected the generic exception in favor of returning None, added whitespace and case normalization, implemented guard clauses against empty inputs, and verified behavior with 8 unit and fallback integration tests in `tests/test_h1_rule_by_id.py`. Full review documented in `docs/lab3/simble2k/ai_extension_review.md`.

## Dương — PR #16 classroom integration (2026-10-24)

Codex, at Dương's request, verified pinned starter files, ran the unchanged baseline, measured AST/Ruff
metrics, prepared tracking/docs and integrated the main branch. It fixed validation of existing CLI
overrides and added 19 real acceptance cases (90 total). Initial core/service/CLI implementation came
from PR #1 and is not claimed as Dương's original implementation. No personal reports for others were
written in this work. Earlier table entries are retained from PR1 and require each person's verification.
Review/merge, instructor acceptance of the shared-module workflow, and team release remain separate gates.

## Dương — merge closeout (2026-10-25)

Codex assisted the issue/status audit and review of PR #17. PR #16 was approved by simble2k and merged as a2ad759. Dương contributed CLI validation fixes, 19 acceptance cases, source/baseline measurements, packaging verification and integration documentation. Main validation: 90 pytest cases passed. Other members' AI tools remain their own disclosures.

## PR #17 branch correction — 2026-10-25

At Dương's request, Codex merged main and the AI-disclosure closeout branch into simble2k's branch, preserving both histories. Dương/Codex wired exact ID lookup into the production service, replaced duplicate test-only implementations with real service/CLI tests, and corrected factual worksheet metrics with source hashes. Local result: 107 tests passed; Ruff check/format/BLE passed. Original responder/fixture commits remain credited to simble2k; these fixes are Dương's Codex-assisted contribution. No new personal reflection or independent human verification by Bảo is claimed.
## Trần Quốc Huy — config/logging owner follow-up (2026-10-25)

Người phụ trách code: **Trần Quốc Huy (`tqhuy0602`)**. **Codex hỗ trợ toàn bộ**: đọc plan và code nền,
đề xuất và trực tiếp chỉnh implementation/tests, chạy kiểm tra, đo AST/Ruff, sửa tên tác giả,
soạn worksheet/reflection nháp và chuẩn bị branch/PR. Code/tests/docs do AI tạo được giữ lại.
Không xác nhận các claim Antigravity/"human verification" trong bảng cũ; đó là dữ liệu nhận từ PR1.

Thay đổi thực tế: giới hạn provider stub/template; validate multiplier hữu hạn và các miền số;
bỏ broad catch config, thông báo lỗi không chứa giá trị environment; loại key khỏi model serialization;
quản lý handler JSON theo stream stderr hiện tại. Tests: 113 passed trên Python 3.11, Ruff check/BLE đạt;
worksheet ghi số đo thật trong `docs/lab3/tqhuy0602/metrics.json`. Peer review, CI đúng SHA,
đọc H3 cá nhân và nộp LMS được theo dõi riêng, không tự đánh dấu hoàn thành.

## Trần Quốc Huy — H1 session ID proposal (2026-10-25)

Code owner: **Trần Quốc Huy**. **Codex hỗ trợ toàn bộ**, including the retained initial proposal,
implementation, assisted review/three real improvements, 16 new cases and the report.
The existing --log-level flag is not claimed as new. Validation: 129 pytest passed, Ruff check/format passed
on macOS/Python 3.11.16. Initial proposal/report live under docs/lab3/tqhuy0602.
Draft depends on core PR19/HOME-01; no human approval, H1 merge or personal reading is asserted.


## Minh classroom correction — 2026-10-26

Dương requested Codex to fix Minh's remaining classroom items. Codex changed pure credit parsing and
integer validation, added 25 tests, measured/corrected Minh's worksheet and code-smell mapping, and
prepared issue/PR tracking. Original implementation and reflections remain attributed to Minh/PR1;
these follow-up edits are not claimed as Minh's personal actions. H1/H2/H3 are outside this correction.


## Quyền classroom correction — 2026-10-26

Dương asked Codex to fix Quyền's remaining classroom work and merge PR24 after validation. Codex wrote
CSV/JSON validation and concrete exception handling, 37 regression cases, measured worksheet corrections
and issue/PR evidence. Existing runtime authorship and original reflections remain attributed to PR1/Quyền;
these fixes and measurements are not described as Quyền's personal manual work. No reading/hours or
H1/H2/H3 completion is invented.


## Dương classroom coordination/index closeout — 2026-10-26

At Dương's request, Codex verified live merged PRs, issue states, main checks and collaborator access,
prepared the five-member classroom submission/worksheet index and corrected stale tracking. Runtime
code and personal worksheets/reflections are unchanged in this documentation-only task. The source
commit, test provenance and dated API snapshot are linked in docs/submissions/week3.md. Huy/Bảo personal
confirmations, peer review, final issue #10 closure and LMS submission are not fabricated.

## Dương H1 follow-up — 2026-10-27

At Dương's request Codex implemented `--show-sources` after finding that the planned
`--json` feature already existed in the core. It displays the IDs and titles returned
by the service in plain text, supports interactive mode and fallback, and rejects a
redundant combination with `--json`. Tests cover those cases and source-free answers.
Codex wrote the implementation, tests, and this disclosure; Dương's independent
review, a preserved initial proposal with three documented review improvements,
peer review, and a merged H1 PR remain outstanding. No claim of personal completion
is made by this entry.

## Quyền H1 draft — 2026-10-30

At the user’s request Codex implemented and tested the `--list-rules` feature, added documentation and flagged unverified claims in the existing report. Quyền’s independent review, three evidenced improvements, personal confirmation and peer review remain pending.


## Phan Quỳnh Quyền — Lab04 REST API, Offices H1 & Part F Rate Limiting (2026-11-02)

Người thực hiện: **Phan Quỳnh Quyền (pqquyenn)**. Hỗ trợ bởi **Antigravity AI**:
- Hỗ trợ triển khai bài thực hành Warm-up P1–P5 (practice/hello_api.py, practice/test_hello_api.py).
- Xây dựng tầng HTTP API src/assistant_api/ kết nối với AssistantService của core Lab 3:
  - POST /v1/chat (T1) hỗ trợ validation chuỗi trắng, trả đầy đủ trường ChatResponse.
  - POST /v1/feedback (T2) và GET /v1/feedback (T3) bảo vệ bởi admin key.
  - GET /v1/weather (T4) với kiểm thực cấu trúc upstream và fallback cache cũ stale=True.
- Hoàn thiện bài tập H1 chuyên trách: thêm OfficeDirectory.all() trong src/assistant_core/knowledge.py, endpoint GET /v1/offices trả danh sách văn phòng sắp xếp theo thứ tự bảng chữ cái và kiểm thử 2 test case theo yêu cầu.
- Bật Part F rate limiting bắt buộc theo IP client bằng RateLimiter và RATE_LIMIT_PER_MIN.
- Kiểm thử độc lập: toàn bộ 240 tests trong 	ests/ và 5 tests warm-up đều pass; kiểm tra lint/format Ruff 100% đạt chuẩn; chạy kiểm chứng curl thực tế lưu tại docs/lab4/pqquyenn/curl_tests.log.


## Minh H1 feature — 2026-10-30

Minh implemented the `--credit-rate` CLI override option allowing users to override `settings.credit_rate_vnd` for single runs and interactive sessions. AI coding assistant (Antigravity AI) was used to scaffold CLI arguments and initial proposals. Minh manually audited the code and made three concrete improvements: kept `tuition()` pure by passing overrides via `Settings` at the CLI boundary, rejected non-positive credit rates with non-zero exits, and preserved session isolation. Dedicated test suite added in `tests/test_h1_credit_rate.py`. Report documented in `docs/lab3/luongnhatinh/ai_extension_review.md`.




## Trần Quốc Huy — nộp H2 qua GitHub PR #41 (02/11/2026)

Huy yêu cầu nộp bài và chọn rõ “Nộp qua PR #41 trên GitHub”. Codex giữ nội dung H2
hiện tại đúng 5 dòng, cập nhật hồ sơ/PR để gửi review, giữ ghi nhận AI hỗ trợ.
Đây là chỉ định nộp bản hiện tại; không khẳng định Huy tự viết, đã tự đọc/diễn đạt lại,
đã có peer approval hoặc đã nộp LMS.





## Trần Quốc Huy — Lab04 (01/11/2026)

Theo yêu cầu “Làm phần của Trần Quốc Huy”, Codex đọc PLAN_TUAN4 và main thực tế,
dùng scaffold/học liệu chính thức tại a848a96, triển khai P1–P5, T1–T4, H1 cá nhân,
Settings/env/admin auth và các test config/weather bằng MockTransport/clock giả.
Codex hỗ trợ toàn bộ code, tests, contract, bản nháp reflection, Git và minh chứng curl/Swagger;
các phần AI tạo được giữ lại và disclose. Core nhóm tuần 3 và fixtures chung được bảo toàn.

Kết quả local Python 3.11.16: 274 passed, 1 skipped bonus; practice 5 passed;
Ruff lint/format/BLE đạt; curl thật và POST chat qua Swagger trả đúng status.
Chưa nhận Huy tự viết/đọc reflection, tự review hoặc đã nộp LMS.
Chi tiết và các mục cần xác nhận ở `docs/lab4/tqhuy0602/status.md`.

## 2026-11-13 — Huy Lab05 config, privacy and personal practice

Codex used the Lab05 public materials at `d795a1a` to implement configuration, privacy checks, personal Q1–Q15/D1–D3/R1–R2, the H2 query and privacy notes for H3. It ran the original school checker and tests, exercised R1/R2 with the starter, verified the API integration and Uvicorn restart, and drafted local review notes for PR #44. The code, test evidence and notes under [Huy's Lab05 work](lab5/tqhuy0602/status.md) are AI-assisted and have no recorded independent human review.

In accordance with course guidelines and the Git & GitHub tutorial (Chapter 18.11), all AI assistant interactions used for scaffolding, refactoring, and code analysis are recorded below.





## 2026-11-03 — Dương-requested correction of Huy PR41

At Dương's request, Codex enabled Part F for chat, removed the Lab04 rate-limit
skip, and restored the Week 3 tests/test_config.py byte-for-byte. API configuration
cases and their environment fixture now live in tests/test_api_config.py.
RateLimiter uses a lock for concurrent chat handlers. These corrections are
AI-assisted, not claimed as Huy's independent manual work.






## Bảo (`simble2k`) — Lab 04 REST API, Schemas & Feedback (2026-11-01)

Code owner: **Phạm Quốc Bảo (`simble2k`)**. Antigravity AI hỗ trợ triển khai cấu trúc schemas, validation (đặc biệt là lọc chuỗi toàn khoảng trắng cho `POST /v1/chat` và ràng buộc rating cho feedback), endpoints T1–T4, H1 `OfficeDirectory.all()`, bộ fixtures kiểm thử độc lập trong `tests/test_api.py`, tài liệu `docs/lab4/api_contract.md` và dàn ý reflection.
Bảo đã trực tiếp kiểm tra mã nguồn, chạy kiểm thử cục bộ (`pytest -q`, `ruff check`, `ruff format`), xác minh kết quả curl script và đối chiếu Swagger UI.

On 2026-11-02, following updated homework guidance designating Part F rate limiting as required for team submission, Antigravity AI assisted in implementing thread-safe rate limiting on `POST /v1/chat`, unskipping unit test coverage, adding client isolation and sliding window expiry tests, and handling upstream malformed weather JSON payloads without modifying Week 3 tests. Bảo verified all 231 pytest unit tests, Ruff lint and format checks locally.

On 2026-11-02 (follow-up review P2 fix), following peer review by Dương (`baoduong2342007`) on PR #39, Antigravity AI assisted in preventing non-finite numbers (NaN, Infinity, -Infinity) from entering the weather cache by configuring `Field(allow_inf_nan=False)` on `Weather` schema and adding explicit `math.isfinite()` validation in `WeatherClient.current()`. Non-finite values are caught, triggering upstream retries, falling back to stale cache if present (HTTP 200 stale), or raising `ExternalServiceError` (HTTP 503) without crashing serialization (HTTP 500). Added regression tests for both cached and non-cached scenarios (236 passed, 0 skipped).







## 2026-11-03 — Dương-requested correction of Bảo PR39

At Dương's request, Codex validated all required upstream fields before caching,
including time/weather_code, and added 18 Lab04 regressions for invalid payloads
with/without a stale cache. Missing metadata now follows retry/503 or stale-cache
fallback. This correction is AI-assisted; no independent manual work is claimed.
Existing Week 3 tests are unchanged.








## Dương — Lab04 API (2026-11-01)

At Dương's request, Codex adapted the public Lab04 starter and warm-up, wired the
existing Lab03 core into FastAPI, implemented chat, feedback, weather and offices,
added tests, extended CI and wrote the API contract. Source: CSC10014
public_materials commit a848a96d44876d4baee5eabe645114cf56d0b82f. Local checks:
223 passed and 1 optional skip before the added settings test; the focused API and
practice run passed 17 tests with 1 optional skip. Ruff checks passed; the curl log
is in docs/lab4/curl-results.txt. GitHub CI passed on Python 3.10 and 3.12. Dương
must review and explain the work and write the required personal reflection. No
human review, hours, LMS submission or group approval are claimed.

Codex also captured the Swagger chat screenshot and wrote the five-line reflection in docs/lab4/baoduong2342007/reflection.md; it is AI-written and Dương should review and personalize it before submission.

On 2026-11-01, after Dương supplied the updated homework instruction requiring Part F, Codex enabled the chat rate limit and updated Lab04 tests and documentation. Existing Week 3 tests were not modified.









## 2026-11-02 — Dương weather correction and assisted review

Codex validated the upstream weather structure and finite numeric values before caching, added 14 regression cases in a new Lab04 test file, and ran the full suite: 240 passed; practice: 5 passed; Ruff lint/format passed. Week 3 tests were not edited. Codex also inspected PR39 head e253d54 and ran focused API/practice checks (24 passed), finding a remaining non-finite-temperature serialization failure; see docs/lab4/baoduong2342007/review-bao.md. No human approval or LMS submission is asserted.










## 2026-11-03 — Dương-requested correction of Minh PR35

At Dương's request, Codex validated the upstream weather payload before caching,
including finite temperature and wind values, and added 14 Lab04 regression cases
for 503 and stale-cache fallback. This assisted correction is not attributed as
Minh's independent manual work. Existing Week 3 tests are unchanged.









## 2026-11-03 — Dương requested remaining repository closeout

Codex synchronized PR31 with the integrated Lab04 main, retained --list-rules and its tests, corrected the false frozen-Rule claim, and rewrote Dương’s H1 report around the actual --show-sources feature. Reports describe assisted implementation and do not invent owner reading or independent AI review. LMS submission is handled by Dương.

## 2026-11-07 — Lab05 integration preparation

Codex prepared the SQLModel dependency and a draft API/repository integration contract for Dương. The database and configuration implementations and the API wiring remain to be completed and reviewed by the team.
## 2026-11-10 — Bảo (`simble2k`) Lab 05 Persistence & Database Implementation

Phạm Quốc Bảo used Antigravity AI to plan and scaffold the Lab 05 database persistence layer according to `PLAN_TUAN5.md`.
Implemented `src/assistant_api/db.py` (SQLModel models `ChatSession`, `Interaction`, `Feedback`, helper methods, and `Repository` with R1 `add_feedback` and R2 `list_feedback`).
Created unit tests in `tests/test_lab5_db.py` and restart persistence verification in `tests/test_lab5_persistence.py`.
Configured `sqlmodel>=0.0.22` in `pyproject.toml` and `requirements.txt`.
Verified all 331 pytest test cases, Ruff lint/formatting, SQL practice answers (15/15), and school repository tests (5/5).
Conducted peer review for Minh's PR (`docs/lab5/simble2k/review-minh.md`) and compiled H3 schema analysis in `docs/lab5/simble2k/status.md`.


## 2026-11-11 — Lab05 API integration

Codex integrated the API on Dương’s local branch using Bảo’s PR #46, provisionally added configuration pending Huy’s work, repaired a concurrent first-session insertion race, added integration tests and reviewed PRs #45 and #46. Personal practice snapshots were adapted from Minh’s PR #45 and are labeled accordingly. Validation and remaining limitations are recorded in `docs/lab5/baoduong2342007/`.

## 2026-11-27 — Lab 07 group closeout

Codex collected the five personal PR snapshots, adapted New chat from Minh and Quyền, extended the SQLite restart test using Bảo's coverage of both ratings, and ran the shared validation. The Lab 07 index attributes the work and records the need for real outside-team H1 observations and personal H2 confirmation. Minh's review report identifies its reviewer as AI UX/QA.

## 2026-11-27 — Bảo (`simble2k`) Lab 07 H1 & H2 Follow-up

Code owner: **Phạm Quốc Bảo (`simble2k`)**. Following Hà's live usability test session on `http://localhost:8501`, Antigravity AI assisted with:
- Diagnosing why mixed English–Vietnamese/shorthand queries (e.g. `"118 credits có đăng kí làm khóa luận được kh"`) abstained while `"tui mất studnet card thì làm lại ở đâu"` matched `S26#3`, and implementing the UI fix (`c655f34`) in `ui/logic.py`, `ui/app.py`, and `tests/test_lab7_bao_h1.py` (English-only input placeholder, rephrase guidance on mixed/shorthand escalations, and one-click `"💡 Try in English: ..."` buttons).
- Capturing matched `1280x800` before/after screenshots, completing `docs/lab7/simble2k/user_test_observations.md`, and updating the 2-sentence PAIR note in `docs/lab7/simble2k/reading.md`.

## 2026-12-04 — Huy (`tqhuy0602`) Lab 08 H1

Hàm được rà là `parse_credits` trong `src/assistant_core/tools.py`. Dòng ghi ngày 24/10 về Deterministic Tools & CI Workflow ghi nhận Antigravity AI hỗ trợ regex trích tín chỉ. Codex dùng năm test mới cho truy vấn rỗng, số 0, số nguyên 80 chữ số, truy vấn tiếng Việt và đầu vào sai kiểu.

Mốc gốc đạt 4/5. Đầu vào số nguyên gây `TypeError` từ regex, nên Codex thêm kiểm kiểu ở đầu hàm và chuyển tình huống này thành `InvalidRequest` với thông báo rõ. Sau sửa đạt 5/5. Parser giữ giá trị số nguyên gồm số 0 và số rất lớn, còn hàm tính học phí kiểm tra giới hạn tín chỉ. Test ở `tests/test_lab8_huy_h1.py`.

Codex hỗ trợ viết mã, chạy test, soạn báo cáo và dự thảo hai câu H2 của Huy. Huy đã duyệt nội dung hai câu H2 ngày 04/12/2026.

## Dương — Lab 08 (2026-12-04)

Codex hỗ trợ giải conflict PR #64, viết ba kiểm thử UI từ hồ sơ D.4 và kiểm toán H1 cho
`format_output` từ phần `--show-sources` đã dùng AI ở Lab 03. Năm ca H1 đạt, gồm kiểm
kiểu tại model `Response`; hàm định dạng giữ nguyên. Codex bổ sung bằng chứng ba ca
hồi quy lỗi trên starter Lab 07 và đạt trên nhánh cá nhân, rồi soạn hai câu H2 dựa trên
tài liệu đọc. Các ca UI lấy từ kiểm thử kỹ thuật D.4.
Xem [bàn giao và kết quả Lab 08](lab8/baoduong2342007/status.md).
