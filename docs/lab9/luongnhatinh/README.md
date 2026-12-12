# Lab 09 · Phần việc của Minh (`luongnhatinh`)

Nhánh: `lab09/luongnhatinh-ci` (từ commit gốc `0955e43866a355f223413552104dab0a8bcae812`)  
Phạm vi tệp: `.github/workflows/ci.yml`, `scripts/check_lab9.py`

## 1. Tóm tắt thay đổi (C4)

- Bổ sung `scripts/check_lab9.py` từ starter Lab 09 (`584e2d8bcbc882eaf462c623fdd31f356560af4d`).
- Mở rộng `.github/workflows/ci.yml`:
  - Kích hoạt workflow khi `push` lên `main` và `pull_request` vào `main` hoặc `integration/lab09`.
  - Giữ nguyên ma trận Python `3.10` / `3.12` cùng các bước luyện tập, `ruff`, `redteam` và `eval` hiện có, đồng thời thêm bước `run: pytest -q` riêng để đáp ứng `scripts/check_lab9.py`.
  - Thêm job tổng hợp `test` (`needs: test-and-lint`, `if: always()`) kiểm tra kết quả ma trận và trả lỗi nếu có nhánh thất bại.
  - Thêm job `docker` (`needs: test`) build cả `study-assistant-api:${{ github.sha }}` và `study-assistant-ui:${{ github.sha }}`, chạy API container ở chế độ `LLM_PROVIDER=stub`, kiểm tra `GET /health` với timeout 20 giây (exit 1 nếu không đạt HTTP 200) và smoke-test `POST /v1/chat`.
- Tên các check hiển thị trên GitHub Actions: `test-and-lint (3.10)`, `test-and-lint (3.12)`, `test`, `docker`.

## 2. Kết quả kiểm tra cục bộ

- `python scripts/check_lab9.py`: đạt toàn bộ 4/4 mục CI (`CI runs on pull requests`, `CI runs ruff`, `CI runs pytest`, `CI builds the Docker image`); 14 mục còn lại thuộc `Dockerfile`, `.dockerignore` và `compose.yaml` sẽ đạt `0 to fix` sau khi ghép đủ PR trên `integration/lab09`.
- `python -m ruff check .` và `python -m ruff check --select BLE .`: `All checks passed!`
- `python -m ruff check scripts/check_lab9.py` và `python -m ruff format --check scripts/check_lab9.py`: đạt.
- `.venv\Scripts\pytest.exe -q`: `706 passed, 1 warning in 218.73s`.

## 3. H2 · Twelve-Factor App (Yếu tố V: Build, Release, Run)

Dự án tách riêng giai đoạn **Build** thông qua `Dockerfile`, `Dockerfile.ui` và job `docker` trong GitHub Actions để đóng gói mã nguồn cùng các gói phụ thuộc cố định thành image bất biến gắn thẻ theo commit SHA. Ở giai đoạn **Release** và **Run**, cấu hình môi trường như `LLM_PROVIDER`, `API_ADMIN_KEY` hay `DATABASE_URL` được nạp qua `.env` lúc khởi chạy container trong `compose.yaml` mà không cần sửa hay build lại image, đảm bảo cùng một bản build có thể chạy nhất quán ở nhiều môi trường khác nhau.
