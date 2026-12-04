# F · Phiếu kiểm tra phòng thủ của Huy

Chuẩn bị để Bảo và Quyền dùng khi trao đổi. Ngày kiểm tra local 04/12/2026. API chạy trong tiến trình, DB SQLite tạm và provider stub. Các khóa, mã phiên và nội dung trong fixture là dữ liệu giả.

| Ca | Điều cần xác nhận | Kết quả local | Đối chiếu |
| --- | --- | --- | --- |
| D1 | Hai đường dẫn admin từ chối khi thiếu hoặc sai khóa | 401 | `test_admin_reads_require_a_valid_key` |
| D2 | API vô hiệu đọc admin nếu chưa cấu hình khóa | 401 | `test_admin_reads_disabled_without_configured_key` |
| D3 | Chat quá dài, sai kiểu hoặc toàn khoảng trắng dừng trước service | 422, service chưa gọi | `test_invalid_chat_stops_before_processing` |
| D4 | JSON thiếu dấu đóng trả lỗi theo schema | 422, `invalid_request` | `test_malformed_json_returns_a_structured_error` |
| D5 | Rating ngoài kiểu số nguyên JSON bị từ chối | 422, không có bản ghi feedback mới | `test_feedback_rating_requires_a_json_integer` |
| D6 | Vượt quota chat dừng trước service | Hai lượt đầu 200, lượt thứ ba 429 | `test_chat_throttle_does_not_dispatch_extra_requests` |
| D7 | Provider lỗi vẫn trả fallback có nguồn, log không chứa marker bảo mật | 200, retrieval degraded, H26#5.3, log chỉ có loại lỗi | `test_provider_fallback_logs_only_error_type` |
| C1 · đối chứng | Đọc feedback với khóa giả được cấu hình | 200 | `test_admin_reads_require_a_valid_key` |
| C2 · đối chứng | Giá trị feedback nguyên hợp lệ vẫn được lưu | 201 | `test_feedback_rating_requires_a_json_integer` |

## Debrief cần xác nhận cùng nhóm bạn

- Nhóm bạn, người tham gia và ngày giờ chờ Bảo xác nhận.
- Kết quả đối chiếu cùng nhóm bạn và mức độ đã thống nhất đang chờ buổi trao đổi.
- [Bộ chính thức local](official-check.md) và [phát hiện đề xuất để Quyền tổng hợp](failure-notes.md).
