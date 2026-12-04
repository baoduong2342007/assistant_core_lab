# Lab 08 · Bàn giao của Dương

Kiểm tra ngày 04/12/2026 trên Windows, Python 3.12.14 và `LLM_PROVIDER=stub`. [PR cá nhân #66](https://github.com/baoduong2342007/assistant_core_lab/pull/66) đã đồng bộ với `main` tại `bbbce1f`, gồm [PR #65 của Huy](https://github.com/baoduong2342007/assistant_core_lab/pull/65) và [PR #64 của Minh](https://github.com/baoduong2342007/assistant_core_lab/pull/64). [Học liệu Lab 08](https://github.com/CSC10014-at-fit-hcmus/public_materials/tree/397639e11ac3bb47516d5de8211ccbfb3955794a/lab08).

| Phần | Kết quả đã xác minh |
| --- | --- |
| A–C | Chạy 7 test warm-up trên mã điểm số gốc của môn cho kết quả 3 lỗi dự kiến và 4 đạt. Cùng bộ test trên repo nhóm đạt 7/7. |
| D · G1 | Bộ kiểm tra chính thức chạy qua FastAPI `TestClient`, SQLite in-memory và stub đạt 12/12 trên nhánh cá nhân. |
| E · UI/API | Ba test từ kiểm thử kỹ thuật D.4 có kết quả **3 fail trên starter Lab 07** và **3 pass trên nhánh cá nhân**. AppTest chạy với FastAPI thật và SQLite tạm. [Minh chứng D.4 tuần 7](../../lab7/baoduong2342007/demo_results.md) · [Test hồi quy](../../../tests/test_my_regressions.py). |
| H1 | Năm ca kiểm `format_output`: rỗng, số 0 dạng văn bản, 100.000 ký tự, tiếng Việt có nguồn và sai kiểu tại ranh giới `Response`. Cả năm đạt. [Bằng chứng AI hỗ trợ từ Lab 03](../../lab3/baoduong2342007/ai_extension_review.md) · [Test H1](../../../tests/test_lab8_duong_h1.py). |
| H2 | [Hai câu trả lời](reading.md) về rủi ro từ tài liệu truy xuất và kiểm tra grounding, có nguồn đọc. |
| Suite đầy đủ | Nhánh cá nhân đạt 643 test chính và 25 test practice. Ruff lint, format và BLE đều đạt. Pytest ghi một cảnh báo deprecation từ Starlette/AnyIO. |

## Ba ca hồi quy từ D.4

| Ca | Thất bại trên starter Lab 07 tại `ea80fc9` | Kết quả trên nhánh cá nhân |
| --- | --- | --- |
| Trim trước khi gửi | UI gửi cả khoảng trắng đầu và cuối, đẩy câu hỏi 2.000 ký tự vượt giới hạn API. | Gửi đúng 2.000 ký tự sau trim. Câu 2.001 ký tự bị chặn ở UI. |
| Khôi phục sau khi backend ngắt | Khi API hoạt động trở lại, giao diện lỗi tại bước L1 nên không hiển thị nguồn. | UI giữ phiên và lịch sử, rồi hiển thị nguồn `S26#3` cho câu trả lời sau khôi phục. |
| Thử lại feedback | Starter đánh dấu đã lưu ngay khi API trả HTTP 500. | Lượt lỗi có thể thử lại. SQLite có đúng hai đánh giá gắn với hai mã phản hồi tương ứng. |

Phiếu H1 tuần 7 của Dương chưa ghi nhận buổi thử với người ngoài nhóm. Ba ca trên dùng kết quả kỹ thuật D.4. [Phiếu H1](../../lab7/baoduong2342007/user_test_observations.md).

Cần Huy review bài cá nhân, kết quả trao đổi và debrief của nhóm bạn, rồi xác nhận catalogue cùng Tech Lead trước khi phát hành `v0.8-tested`. Hạn ngày cụ thể và việc nộp bài cần xác nhận trên LMS.
