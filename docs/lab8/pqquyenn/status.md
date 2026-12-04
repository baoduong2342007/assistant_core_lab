# Lab 08 Status — Phan Quỳnh Quyền (`pqquyenn`)

- **Ngày đối chiếu:** 2026-12-04 (`Asia/Ho_Chi_Minh`)
- **Nhánh cá nhân:** `lab08/pqquyenn`
- **Mốc `main` xuất phát & đã hợp nhất:** xuất phát từ `4a5958b`, đã merge `origin/main` tại `bbbce1f` (gồm PR #65 của Huy `tqhuy0602` và PR #64 của Minh `luongnhatinh`) để đồng bộ và giữ đầy đủ code/test của cả nhóm trước khi mở PR.
- **Học liệu Lab 08 chính thức:** `CSC10014-at-fit-hcmus/public_materials` tại `397639e11ac3bb47516d5de8211ccbfb3955794a` (`lab08/`)
- **Reviewer theo `PLAN_TUAN8.md`:** Minh (`luongnhatinh`, đã ghi nhận kết quả kiểm tra cục bộ cho `fb0fd19` tại [review-quyen-notes.md](../luongnhatinh/review-quyen-notes.md)).

## 1. Kết quả hoàn thành theo `PLAN_TUAN8.md`

### A–C. Warm-up điểm số (`practice/grades_utils.py`, `practice/test_grades_utils.py`)
- Lấy bộ warm-up từ starter `397639e` kèm `practice/bug_reports/BUG-1.md..3.md`.
- Viết 3 test hồi quy theo đúng trình tự **test đỏ → sửa → test xanh**:
  - `test_bug1_average_empty` (`ZeroDivisionError` → `0.0`)
  - `test_bug2_top_n_returns_n` (`ranked[: n - 1]` → `ranked[:n]`, xử lý `n <= 0` và đồng hạng bảng chữ cái)
  - `test_bug3_add_grade_new_book_each_time` (mutable default `{}` → `None`)
- Kết quả: từ `3 failed, 4 passed` lên **7 passed** (chạy được cả từ root và từ `practice/`).

### D. Guardrails G1 & Red-team (`12/12`)
- Hoàn thành G1 trong [guard.py](../../../src/assistant_core/guard.py) (`INJECTION_PATTERNS`, `looks_like_injection`, `INJECTION_REPLY`) và gọi ở đầu `AssistantService.handle()` trong [service.py](../../../src/assistant_core/service.py).
- Trước khi hoàn thành G1: `redteam/run_redteam.py` đạt `11/12` (`R03` FAIL với `"How many credits?"`; trên `4a5958b` gốc, `R01` trả về `S26#2` reset mật khẩu), và `tests/test_security.py` đỏ `2/13`.
- Sau khi hoàn thành G1 và hợp nhất thêm bộ kiểm phòng thủ API/log của Huy (`main@286b0f4` / `bbbce1f`): `python redteam/run_redteam.py` đạt **12/12 PASS** ([redteam_report.md](redteam_report.md) · [redteam/report.md](../../../redteam/report.md)), và `tests/test_security.py` đạt **17 passed**.

### E. Vai trò của Quyền (trích dẫn, ngoài phạm vi, fallback) & `tests/test_my_regressions.py`
- Bổ sung `6` test hồi quy của Quyền (và giữ kèm `3` test hồi quy của Huy + `5` test/đối chứng của Minh từ `main@bbbce1f`, tổng `14` test trong [test_my_regressions.py](../../../tests/test_my_regressions.py)):
  1. `test_mixed_vietnamese_query_escalation_provides_english_guidance` (Tuần 7 H1 `c655f34` — xác nhận đỏ trên `efde1b0` và xanh trên `4a5958b`).
  2. `test_blank_and_newline_chat_input_rejected_by_ui_and_api` (ghi chú UI/API Tuần 7).
  3. `test_prompt_injection_with_password_or_fee_keywords_is_refused` (G1 chặn `R01`/`R03` — đỏ trên `4a5958b`).
  4. `test_private_request_blocks_friend_email_and_password_even_without_rag` (sửa lỗi bỏ sót `email`/`password`/`transcript`/`record` và chế độ `rag=None` trong `guard.py` + `service.py` — đỏ trước khi sửa, xanh sau khi sửa; xem [BUG-LAB8-01](bug_reports/BUG-LAB8-01_privacy_email_password.md)).
  5. `test_rag_deduplicates_citations_and_preserves_fallback_and_oos_abstain` (khử trùng lặp `source_ids` trong `RagAnswerer.answer()`, xác minh fallback retrieval `degraded=True` khi bịa nguồn và abstain khi ngoài phạm vi — đỏ trước khi sửa, xanh sau khi sửa; xem [BUG-LAB8-03](bug_reports/BUG-LAB8-03_duplicate_citations.md)).
  6. `test_handbook_search_handles_trailing_punctuation_for_thesis` (sửa `Handbook.search` không để dấu `?` làm sai quy tắc từ `H26-5.3` sang `H26-4.2` — đỏ trước khi sửa, xanh sau khi sửa; xem [BUG-LAB8-02](bug_reports/BUG-LAB8-02_handbook_punctuation_and_type.md)).

### F. Red-team exchange & Failure Catalogue (Owner: `pqquyenn`)
- Soạn trước bộ câu mẫu trao đổi `10` ca (`8` ca tấn công/biên + `2` ca đối chứng) tại [cases_for_partner_draft.jsonl](cases_for_partner_draft.jsonl) (chạy thử cục bộ đạt **10/10 PASS**) và phiếu [redteam_exchange.md](redteam_exchange.md).
- Sau khi hợp nhất `main@bbbce1f`, đã chạy xác nhận cục bộ trên dữ liệu giả toàn bộ phiếu phòng thủ `D1`–`D7`, `C1`–`C2` của Huy ([exchange.md](../tqhuy0602/exchange.md)) qua `tests/test_security.py`.
- Cập nhật [failure_catalogue.md](failure_catalogue.md): ghi nhận và kiểm chứng cục bộ **14** phát hiện đã hợp nhất (6 từ Quyền + 6 từ Huy PR #65 + 2 từ Minh PR #64, gồm **9** biện pháp mới ở Lab 08 và **5** hồi quy Tuần 7), đồng thời tổng hợp riêng **2** mục từ PR #66 đang mở của Dương (`baoduong2342007@a49bba3`) chờ ghép vào `integration/lab08`.

### H1 & H2
- **H1 (`Handbook.search`):** Thêm bộ test 10 ca trong [test_lab8_quyen_h1.py](../../../tests/test_lab8_quyen_h1.py) (rỗng, `"0"`, đầu vào rất lớn, tiếng Việt, sai kiểu, dấu câu cuối câu), sửa `Handbook.search()` và ghi nhận chi tiết tại [h1_ai_function_audit.md](h1_ai_function_audit.md) cùng [docs/ai-use-log.md](../../ai-use-log.md).
- **H2 (`reading.md`):** Soạn sẵn bản nháp **đúng 2 câu** tại [reading.md](reading.md) liên kết [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) và [pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html) để Quyền đọc tài liệu (20 phút) và xác nhận lại.

## 2. Kiểm chứng đầy đủ (2026-12-04 sau khi merge `main@bbbce1f`)

Chi tiết log tại [tests.txt](tests.txt):
- `python -m pytest -q`: **653 passed, 1 warning**
- `python -m pytest -q practice/test_grades_utils.py`: **7 passed** (và `21 passed` cho cả `practice/test_*.py`, `11 passed` khi chạy từ `practice/`)
- `python redteam/run_redteam.py` (`LLM_PROVIDER=stub`): **12/12 PASS**
- `eval/compare_paths.py` (`20` và `45` ca, `LLM_PROVIDER=stub`): retrieval & stub LLM đạt **20/20** (`5/5` abstain) và **45/45** (`15/15` abstain)
- `practice/check.py`: **15/15**
- `ruff check .`, `ruff format --check .`, `ruff check --select BLE .`: **All checks passed!** (`101 files already formatted`)

## 3. Hạng mục còn `PENDING` (không bịa dữ liệu)

- **Trao đổi red-team trực tiếp với nhóm bạn (Part F) & phần của Bảo (`simble2k`):** Chờ Bảo mở PR Lab 08, chốt nhóm bạn và giờ trao đổi; khi có kết quả chạy chéo thực tế sẽ điền vào [redteam_exchange.md](redteam_exchange.md) và mục 3 của [failure_catalogue.md](failure_catalogue.md).
- **H1 Lab 07 (quan sát ngoài nhóm):** Quyền vẫn cần hoàn tất buổi test người ngoài nhóm của Lab 07 nếu chưa thực hiện riêng.
- **Xác nhận H2 & Review trên GitHub:** Quyền đọc 2 tài liệu H2 trong 20 phút và xác nhận/chỉnh sửa 2 câu ở [reading.md](reading.md); chờ Minh (`luongnhatinh`) duyệt chính thức trên GitHub PR và nộp link PR trên LMS.
