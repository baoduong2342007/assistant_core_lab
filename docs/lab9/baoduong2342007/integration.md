# Bàn giao tích hợp Lab 09

Tạo nhánh thành phần từ `0955e43866a355f223413552104dab0a8bcae812` và mở PR vào `integration/lab09`. Lấy đúng các tệp được giao từ starter tại `584e2d8bcbc882eaf462c623fdd31f356560af4d`. [Commit gốc của nhóm](https://github.com/baoduong2342007/assistant_core_lab/commit/0955e43866a355f223413552104dab0a8bcae812) · [Starter Lab 09](https://github.com/CSC10014-at-fit-hcmus/public_materials/tree/584e2d8bcbc882eaf462c623fdd31f356560af4d/lab09)

| Phụ trách | Nhánh | Tệp hoặc phần việc | Reviewer |
| --- | --- | --- | --- |
| Dương | `lab09/baoduong2342007-warmup` | `practice/hello-docker/` | Huy |
| Huy | `lab09/tqhuy0602-api-image` | `Dockerfile`, `.dockerignore`, phụ thuộc API nếu cần | Quyền |
| Quyền | `lab09/pqquyenn-compose` | `Dockerfile.ui`, `requirements-ui.txt`, `compose.yaml`, `.env.example` | Minh |
| Minh | `lab09/luongnhatinh-ci` | `.github/workflows/ci.yml`, `scripts/check_lab9.py` | Bảo |
| Bảo | `lab09/simble2k-verification` | `docs/runbook.md`, `lab09/worksheets/deployment_evidence.md` | Dương |

API dùng cổng `8000` và `GET /health`. UI dùng cổng `8501` và gọi API tại `http://api:8000` trong Compose. Tạo `.env` cục bộ với chế độ stub và dữ liệu demo, gắn volume SQLite tại `/data`.

Sau khi các PR thành phần được review và ghép, ghi kết quả `python scripts/check_lab9.py` và link hai check `test`, `docker` vào PR tích hợp. Bảo kiểm tra Compose, UI và SQLite trên bản clone mới. Khi hai check hiện xanh, bổ sung chúng vào danh sách required checks của `main` cùng các check Foundation hiện tại. Gắn tag `v0.9-deploy` sau khi CI và minh chứng triển khai xác nhận đúng commit trên `main`.
