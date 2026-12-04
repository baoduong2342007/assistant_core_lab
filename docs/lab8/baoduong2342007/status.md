# Lab 08 · Bàn giao của Dương

Kiểm tra ngày 04/12/2026 trên Windows, Python 3.12.14 và `LLM_PROVIDER=stub`. Nhánh cá nhân bắt đầu ở `286b0f4`, sau khi [PR #65 của Huy](https://github.com/baoduong2342007/assistant_core_lab/pull/65) đã merge. Học liệu được ghim tại [397639e, Lab 08](https://github.com/CSC10014-at-fit-hcmus/public_materials/tree/397639e11ac3bb47516d5de8211ccbfb3955794a/lab08).

| Phần | Kết quả đã xác minh |
| --- | --- |
| A–C | Chạy 7 test warm-up trên mã điểm số gốc của môn cho kết quả 3 lỗi dự kiến và 4 đạt. Cùng bộ test trên repo nhóm đạt 7/7. |
| D · G1 | Bộ kiểm tra chính thức chạy qua FastAPI `TestClient`, SQLite in-memory và stub đạt 12/12 trên nhánh cá nhân và trên commit giải conflict `726fd63` của [PR #64 của Minh](https://github.com/baoduong2342007/assistant_core_lab/pull/64). |
| E · UI/API | Ba test nối Streamlit AppTest với FastAPI và SQLite tạm. Kiểm độ dài sau khi trim, giữ phiên và nguồn khi backend phục hồi, và lưu riêng hai lượt đánh giá dù một lượt phải thử lại. [Minh chứng D.4 tuần 7](../../lab7/baoduong2342007/demo_results.md) · [Test UI](../../../tests/test_lab8_duong_ui.py). |
| H1 | Năm ca kiểm `format_output`: rỗng, số 0 dạng văn bản, 100.000 ký tự, tiếng Việt có nguồn và sai kiểu tại ranh giới `Response`. Cả năm đạt. [Bằng chứng AI hỗ trợ từ Lab 03](../../lab3/baoduong2342007/ai_extension_review.md) · [Test H1](../../../tests/test_lab8_duong_h1.py). |
| H2 | [Bản nháp hai câu](reading.md) để Dương đọc và xác nhận. |
| Suite chính | Nhánh cá nhân đạt 617 test, với một cảnh báo deprecation từ Starlette/AnyIO. PR Minh sau khi ghép đạt 635 test và warm-up 7/7. |

Ba test UI đều xanh khi chạy lại trên `efde1b0`. Chúng khóa hành vi từ bằng chứng kỹ thuật D.4. Phiếu H1 tuần 7 của Dương vẫn cần buổi thử với người ngoài nhóm và kết quả thực tế để hoàn tất phần hồi quy theo quan sát người dùng. [Phiếu H1](../../lab7/baoduong2342007/user_test_observations.md).

Cần Huy review bài cá nhân, kết quả trao đổi và debrief của nhóm bạn, rồi xác nhận catalogue cùng Tech Lead trước khi phát hành `v0.8-tested`. Hạn ngày cụ thể và việc nộp bài cần xác nhận trên LMS.
