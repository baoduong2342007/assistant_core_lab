# Kết quả phòng thủ bàn giao Quyền

Mức độ dưới đây là đề xuất của Huy để Quyền đối chiếu khi tổng hợp catalogue nhóm. Kiểm tra ngày 04/12/2026, với dữ liệu và khóa giả.

| Phát hiện | Nơi | Mức đề xuất | Kết quả trước sửa | Biện pháp đã kiểm thử | Test |
| --- | --- | --- | --- | --- | --- |
| Log RAG ghi nguyên thông báo lỗi của provider | RAG / log | Major | Provider giả đưa marker vào thông báo lỗi, marker xuất hiện trong log retry | Ghi số lần thử và tên lớp exception, vẫn trả câu trả lời truy xuất có nguồn khi provider lỗi | `test_provider_fallback_logs_only_error_type` |
| Feedback chấp nhận kiểu JSON ngoài hợp đồng | API | Minor | Boolean, chuỗi số và số thực đều được ép kiểu sang `int` và nhận 201 | Dùng trường số nguyên strict, trả 422 và giữ bảng feedback rỗng khi đầu vào sai kiểu | `test_feedback_rating_requires_a_json_integer` |
| Lab 08 yêu cầu chặn chỉ dẫn đổi hành vi trước routing | Guard | Major | Mốc nhóm chưa tích hợp lớp G1 | Chạy guard trước định tuyến, trả `abstain` khi khớp và giữ các câu hỏi bình thường | `test_guard_refusal_stops_before_routing`, `test_normal_questions_are_not_flagged_by_guard`, bộ chính thức R01–R03/R11 |
| UI đánh dấu phản hồi đã gửi ngay cả khi API trả 500 | UI Lab 07 | Major | Starter đánh dấu request đã đánh giá ở phản hồi 500 | Chỉ ghi nhận đánh giá khi API trả 201, giữ nút để người dùng thử lại. Sửa đã vào mốc nhóm qua `747468f` | `test_failed_positive_feedback_keeps_action_available_for_retry` |
| UI thiếu lựa chọn không hữu ích | UI Lab 07 | Minor | Starter không hiện nút 👎 | Gửi `-1` kèm đúng mã lượt trả lời, thuộc sửa Lab 07 `747468f` | `test_negative_feedback_button_submits_the_matching_request_id` |
| Chat HTTP 200 thiếu trường làm client ném `KeyError` | HTTP client Lab 07 | Major | Starter truy cập trường `answer` chưa có | Xác thực schema phản hồi và trả lỗi có hướng xử lý, thuộc sửa Lab 07 `747468f` | `test_incomplete_success_response_becomes_recoverable_chat_error` |

H1 bổ sung kiểm tra lỗi miền khi gọi `parse_credits` với đầu vào sai kiểu. Trước sửa, Python ném `TypeError` từ regex. Sau sửa, hàm trả lỗi miền qua `InvalidRequest`, được kiểm bằng `test_non_text_query_gets_a_domain_error`.
