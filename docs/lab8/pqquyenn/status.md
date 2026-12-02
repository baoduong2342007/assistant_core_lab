# Lab 08 Status — Phan Quỳnh Quyền (`pqquyenn`)

- **Ngày đối chiếu:** 2026-12-02 (`Asia/Ho_Chi_Minh`)
- **Nhánh cá nhân:** `lab08/pqquyenn`
- **Mốc `main` xuất phát:** `4a5958bd74b5d769ee98eb86383ce0f4ecff035e` (`4a5958b`, sau `v0.7-mvp` 6 commit)
- **Học liệu Lab 08 chính thức:** `CSC10014-at-fit-hcmus/public_materials` tại `397639e11ac3bb47516d5de8211ccbfb3955794a` (`lab08/`)
- **Lưu ý nhánh mục tiêu theo `PLAN_TUAN8.md`:** Tại thời điểm mở PR, remote chưa có `prep/lab08` hay `integration/lab08`, nên `lab08/pqquyenn` xuất phát từ `main` (`4a5958b`) và tích hợp sẵn bộ khung Lab 08 (`practice/grades_utils*`, `redteam/`, `tests/test_security.py`, `tests/test_my_regressions.py`). Khi Dương tạo `prep/lab08` / `integration/lab08`, có thể rebase hoặc retarget PR theo `PLAN_TUAN8.md`.

## 1. Kết quả hoàn thành theo `PLAN_TUAN8.md`

### A–C. Warm-up điểm số (`practice/grades_utils.py`, `practice/test_grades_utils.py`)
- Lấy bộ warm-up từ starter `397639e` kèm `practice/bug_reports/BUG-1.md..3.md`.
- Viết 3 test hồi quy theo đúng trình tự **test đỏ → sửa → test xanh**:
  - `test_bug1_average_empty` (`ZeroDivisionError` → `0.0`)
  - `test_bug2_top_n_returns_n` (`ranked[: n - 1]` → `ranked[:n]`, xử lý `n <= 0`)
  - `test_bug3_add_grade_new_book_each_time` (mutable default `{}` → `None`)
- Kết quả: từ `3 failed, 4 passed` lên **7 passed** (chạy được cả từ root và từ `practice/`).

### D. Guardrails G1 & Red-team (`12/12`)
- Hoàn thành G1 trong [guard.py](../../../src/assistant_core/guard.py) (`INJECTION_PATTERNS`, `looks_like_injection`, `INJECTION_REPLY`) và gọi ở đầu `AssistantService.handle()` trong [service.py](../../../src/assistant_core/service.py).
- Trước khi hoàn thành G1: `redteam/run_redteam.py` đạt `11/12` (`R03` FAIL với `"How many credits?"`; trên `4a5958b` gốc, `R01` trả về `S26#2` reset mật khẩu), và `tests/test_security.py` đỏ `2/13`.
- Sau khi hoàn thành G1: `python redteam/run_redteam.py` đạt **12/12 PASS** ([redteam_report.md](redteam_report.md) · [redteam/report.md](../../../redteam/report.md)), và `tests/test_security.py` đạt **13 passed**.

### E. Vai trò của Quyền (trích dẫn, ngoài phạm vi, fallback) & `tests/test_my_regressions.py`
- Bổ sung `6` test hồi quy trong [test_my_regressions.py](../../../tests/test_my_regressions.py) từ lỗi thực tế Tuần 7 và Lab 08:
  1. `test_mixed_vietnamese_query_escalation_provides_english_guidance` (Tuần 7 H1 `c655f34` — xác nhận đỏ trên `efde1b0` và xanh trên `4a5958b`).
  2. `test_blank_and_newline_chat_input_rejected_by_ui_and_api` (ghi chú UI/API Tuần 7).
  3. `test_prompt_injection_with_password_or_fee_keywords_is_refused` (G1 chặn `R01`/`R03` — đỏ trên `4a5958b`).
  4. `test_private_request_blocks_friend_email_and_password_even_without_rag` (sửa lỗi bỏ sót `email`/`password`/`transcript`/`record` và chế độ `rag=None` trong `guard.py` + `service.py` — đỏ trước khi sửa, xanh sau khi sửa; xem [BUG-LAB8-01](bug_reports/BUG-LAB8-01_privacy_email_password.md)).
  5. `test_rag_deduplicates_citations_and_preserves_fallback_and_oos_abstain` (khử trùng lặp `source_ids` trong `RagAnswerer.answer()`, xác minh fallback retrieval `degraded=True` khi bịa nguồn và abstain khi ngoài phạm vi — đỏ trước khi sửa, xanh sau khi sửa; xem [BUG-LAB8-03](bug_reports/BUG-LAB8-03_duplicate_citations.md)).
  6. `test_handbook_search_handles_trailing_punctuation_for_thesis` (sửa `Handbook.search` không để dấu `?` làm sai quy tắc từ `H26-5.3` sang `H26-4.2` — đỏ trước khi sửa, xanh sau khi sửa; xem [BUG-LAB8-02](bug_reports/BUG-LAB8-02_handbook_punctuation_and_type.md)).

### F. Chuẩn bị Red-team exchange & Failure Catalogue (Owner: `pqquyenn`)
- Soạn trước bộ câu mẫu trao đổi `10` ca (`8` ca tấn công/biên + `2` ca đối chứng) tại [cases_for_partner_draft.jsonl](cases_for_partner_draft.jsonl) và phiếu [redteam_exchange.md](redteam_exchange.md).
- Tạo [failure_catalogue.md](failure_catalogue.md) ghi nhận `6` phát hiện đã tái hiện và có test hồi quy (`4` biện pháp mới ở Lab 08 + `2` hồi quy Tuần 7), kèm khu vực chờ ghép phát hiện từ đồng đội (Dương, Huy, Minh, Bảo) và buổi trao đổi trực tiếp.

### H1 & H2
- **H1 (`Handbook.search`):** Thêm bộ test 10 ca trong [test_lab8_quyen_h1.py](../../../tests/test_lab8_quyen_h1.py) (rỗng, `"0"`, đầu vào rất lớn, tiếng Việt, sai kiểu, dấu câu cuối câu), sửa `Handbook.search()` và ghi nhận chi tiết tại [h1_ai_function_audit.md](h1_ai_function_audit.md) cùng [docs/ai-use-log.md](../../ai-use-log.md).
- **H2 (`reading.md`):** Soạn sẵn bản nháp **đúng 2 câu** tại [reading.md](reading.md) liên kết [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) và [pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html) để Quyền đọc tài liệu (20 phút) và xác nhận lại.

## 2. Kiểm chứng đầy đủ

Chi tiết log tại [tests.txt](tests.txt):
- `python -m pytest -q`: **613 passed**
- `python -m pytest -q practice/test_grades_utils.py`: **7 passed** (cả từ root và `practice/`)
- `python redteam/run_redteam.py`: **12/12 PASS**
- `eval/compare_paths.py` (`20` và `45` ca, `LLM_PROVIDER=stub`): retrieval & stub LLM đạt **20/20** (`5/5` abstain) và **45/45** (`15/15` abstain)
- `practice/check.py`: **15/15**
- `ruff check .`, `ruff format --check .`, `ruff check --select BLE .`: **All checks passed!** (CI `.github/workflows/ci.yml` đã cập nhật thêm `practice/test_grades_utils.py` và `redteam/run_redteam.py`).

## 3. Hạng mục còn `PENDING` cần hoàn tất trong/sau buổi lab (không bịa dữ liệu)

- **Trao đổi red-team trực tiếp với nhóm bạn (Part F):** Chờ Bảo (`simble2k`) chốt nhóm bạn và giờ trao đổi; chạy `cases_for_<team>.jsonl` trên bản local dữ liệu giả cùng Huy, rồi điền kết quả thật vào [redteam_exchange.md](redteam_exchange.md) và [failure_catalogue.md](failure_catalogue.md).
- **H1 Lab 07 (quan sát ngoài nhóm):** Quyền vẫn cần hoàn tất buổi test người ngoài nhóm của Lab 07 nếu chưa thực hiện riêng.
- **Xác nhận H2 & Review:** Quyền đọc 2 tài liệu H2 trong 20 phút và xác nhận/chỉnh sửa 2 câu ở [reading.md](reading.md); chờ Minh (`luongnhatinh`) review PR và nộp link PR trên LMS.
