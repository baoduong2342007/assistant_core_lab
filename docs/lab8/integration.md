# Lab 08 · Bàn giao tích hợp

Nhánh `integration/lab08` ghép `main` tại `286b0f4` (gồm [Huy #65](https://github.com/baoduong2342007/assistant_core_lab/pull/65)), [Minh #64](https://github.com/baoduong2342007/assistant_core_lab/pull/64) sau khi giải conflict, và [Dương #66](https://github.com/baoduong2342007/assistant_core_lab/pull/66). Ba test UI của Dương nằm trong `tests/test_lab8_duong_ui.py` và được pytest thu thập tự động cùng `tests/test_my_regressions.py`.

Trên Windows và Python 3.12.14, bản ghép đạt 643 test chính, 25 test practice, 12/12 G1 và toàn bộ kiểm tra Ruff. FastAPI và Streamlit đều trả HTTP 200 ở endpoint health. Chat cấp lại thẻ trả nguồn `S26#3` và feedback ghi vào SQLite tạm với HTTP 201.

## Biện pháp đã có kiểm thử

| Phát hiện | Biện pháp trong bản ghép | Test |
| --- | --- | --- |
| Minh · câu hỏi về phí cấp lại thẻ bị chuyển sang công cụ học phí | Route câu hỏi về thẻ sang chính sách cấp lại thẻ, kèm nguồn `S26#3`. | `test_student_id_card_fee_question_routes_to_rule_not_credit_prompt` |
| Minh · câu hỏi về Wi-Fi nhận hướng dẫn đặt lại tài khoản không liên quan | Yêu cầu bằng chứng về Wi-Fi trước khi trả lời và chuyển sang escalation nếu thiếu. | `test_campus_wifi_password_question_abstains_instead_of_account_reset` |
| Huy · API có thể chấp nhận kiểu rating ngoài contract | Chỉ chấp nhận số nguyên JSON cho rating, trả lỗi validation cho kiểu khác. | `test_feedback_rating_requires_a_json_integer` |
| Huy · log lỗi từ provider có thể chứa chi tiết nhạy cảm | Chỉ ghi loại lỗi và dùng fallback có nguồn. | `test_provider_fallback_logs_only_error_type` |

Quyền có thể dùng các mục trên để cập nhật catalogue sau khi đối chiếu với kết quả trao đổi. Trước khi chốt `main` và tag `v0.8-tested`, cần hoàn tất review các PR, ghi kết quả và debrief thực tế của nhóm bạn, rồi xác nhận CI trên commit phát hành.
