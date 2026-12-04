# Lab 08 · Trần Quốc Huy (`tqhuy0602`)

Nhánh cá nhân `lab08/tqhuy0602`, bắt đầu từ `4a5958bd74b5d769ee98eb86383ce0f4ecff035e` theo mốc dự phòng. Lúc bắt đầu, GitHub chưa có nhánh bàn giao `prep/lab08` hoặc `integration/lab08`. Reviewer dự kiến là Quyền (`pqquyenn`).

## Phần của Huy để tích hợp

- [Kiểm thử phòng thủ API và log](../../../tests/test_security.py) dùng stub và SQLite tạm. Bao gồm xác thực các đường dẫn admin, lỗi validation, giới hạn request và log khi provider lỗi.
- API feedback chỉ nhận rating nguyên theo hợp đồng. Sai kiểu trả 422 trước khi tạo bản ghi.
- Log retry RAG ghi loại lỗi, giữ hoạt động fallback và nguồn trích dẫn. Đầu vào kiểm thử dùng marker giả.
- [Phát hiện và mức độ đề xuất](failure-notes.md) để Quyền đưa vào catalogue. [Phiếu phòng thủ F](exchange.md) có chín ca local, gồm hai ca đối chứng. Chờ Bảo điều phối debrief với nhóm bạn.

## Bài cá nhân và kiểm chứng

| Mục | Kết quả |
| --- | --- |
| A–C · Warm-up | [Starter có 3 lỗi, 4 ca qua](warmup-red.txt). Sau sửa [7/7](warmup-green.txt). [Breakpoint ở `average`](warmup-debugger.txt) xác nhận `scores == []`. |
| D · G1 | Guard chạy trước routing. [Bộ chính thức 12/12](official-check.md) với TestClient, stub và SQLite của bộ học liệu. G1 trên nhánh cá nhân là phần đối chiếu cho Bảo, người phụ trách tích hợp guard. |
| E · Hồi quy | [Ba test](../../../tests/test_my_regressions.py) đều [thất bại trên starter Lab 07](part-e-red.txt) và [qua trên bản nhóm](part-e-green.txt). Nguồn quan sát là kiểm tra kỹ thuật Lab 07 của Huy. Phiếu thử với người ngoài nhóm đang chờ thực hiện. |
| H1 · Rà hàm AI | [5/5](../../../tests/test_lab8_huy_h1.py), có sửa lỗi sai kiểu và [ghi AI-use log](../../ai-use-log.md). |
| H2 · Đọc và phản hồi | Huy đã duyệt [phần trả lời đúng hai câu](reading.md) ngày 04/12/2026. |
| Gate local | [609 pytest qua](pytest.txt) trên Python 3.11.16, macOS arm64. Practice tất cả 25 qua. Ruff lint, format và BLE qua. Pytest còn một cảnh báo từ Starlette/AnyIO đã có ở mốc gốc. |

## Nguồn và tái lập

- Starter chính thức tại `CSC10014-at-fit-hcmus/public_materials@397639e11ac3bb47516d5de8211ccbfb3955794a`, thư mục `lab08`. Để chạy bộ kiểm tra chính thức với code nhánh này, dùng một thư mục tạm chứa thư mục `redteam/` từ mốc đó, đặt `PYTHONPATH` tới `src/` và `ASSISTANT_DATA_DIR` tới `data/` của nhánh, rồi chạy `LLM_PROVIDER=stub python redteam/run_redteam.py` từ thư mục tạm.
- Part E chạy đỏ bằng cùng một tệp test và thư mục `ui/` từ `lab07/starter` tại `ea80fc97f747cadecde2262c9fd934eb2393c082`, trong thư mục tạm. Chạy xanh trên mốc nhóm đã có sửa của Huy ở `747468f`. Đối chiếu [báo cáo kỹ thuật Lab 07 của Huy](../../lab7/tqhuy0602/demo_results.md) và [phiếu thử người dùng](../../lab7/tqhuy0602/user_test_observations.md).
- Từ root nhánh, chạy `python -m pytest -q`, rồi `python -m pytest -q practice/test_grades_utils.py` và `python -m ruff check .`.

Draft PR cá nhân dùng `main` làm đích tạm theo [PR Lab 08 của Minh](https://github.com/baoduong2342007/assistant_core_lab/pull/64) trong khi chờ nhánh bàn giao. Review phần Dương chờ PR tương ứng. Việc nộp LMS thực hiện riêng qua link PR.
