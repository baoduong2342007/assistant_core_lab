# Lab 09 · Trần Quốc Huy (`tqhuy0602`)

## Warm-up D1–D4

Build `hello-api:huy-lab09` từ `practice/hello-docker/` tại commit `913fee5` của Dương trong bản tạm. [PR warm-up](https://github.com/baoduong2342007/assistant_core_lab/pull/70)

```bash
docker build -t hello-api:huy-lab09 practice/hello-docker/
docker run -d --rm --name huy-lab09-hello-1 -p 127.0.0.1:8000:8000 hello-api:huy-lab09
docker run -d --rm --name huy-lab09-hello-2 -p 127.0.0.1:8001:8000 hello-api:huy-lab09
curl -fsS -w ' (HTTP %{http_code})\n' http://127.0.0.1:8000/hello/Lan
curl -fsS -w ' (HTTP %{http_code})\n' http://127.0.0.1:8001/hello/Lan
docker stop huy-lab09-hello-1 huy-lab09-hello-2
```

Cả hai cổng trả `{"message":"Hello, Lan!"}` với HTTP 200. Sau khi đổi lời chào trong bản tạm, lần build dùng lại lớp cài dependencies và build lại từ bước `COPY hello_api.py .`. Container chạy bản đã sửa trên cổng 8002 trả `{"message":"Xin chao, Lan!"}` với HTTP 200.

![Kết quả GET /hello/Lan trên Chrome, cổng 8001](hello-api.png)

## C1–C2

`Dockerfile` cài `requirements.txt` trước khi chép `src/`. Gói cài đặt có metadata từ `pyproject.toml` và `README.md`, cùng prompt `answer_v1.txt`. Dữ liệu demo ở `/app/data`. Uvicorn gọi `assistant_api.main:create_app --factory` trên `0.0.0.0:8000` bằng user `appuser`.

```bash
docker build -t study-assistant-api:0.9 .
docker volume create huy-lab09-api-data
docker run -d --rm --name huy-lab09-api -p 127.0.0.1:8000:8000 \
  --env LLM_PROVIDER=stub \
  --mount source=huy-lab09-api-data,target=/data \
  study-assistant-api:0.9
curl -fsS -w ' (HTTP %{http_code})\n' http://127.0.0.1:8000/health
# Đợi Docker chạy healthcheck rồi xem trạng thái.
docker inspect --format '{{.State.Health.Status}}' huy-lab09-api
docker stop huy-lab09-api
```

Docker Engine `29.5.2` (`linux/arm64`) build thành công image `study-assistant-api:0.9` có ID `358a7f01891f`. Sau khi khởi động, `GET /health` trả `{"status":"ok","version":"1.0.0"}` với HTTP 200 và Docker báo `healthy`.

`docker exec huy-lab09-api id` xác nhận UID `1000` (`appuser`). Kiểm tra trong container xác nhận prompt đã cài, handbook, danh bạ và ba tệp KB demo. `POST /v1/chat` với câu hỏi `tuition for 18 credits and 2 retake` trả HTTP 200 và `9,450,000 VND`. Sau khi tạo lại container với cùng volume, truy vấn SQLite tại `/data/assistant.db` vẫn thấy một bản ghi tương tác. Volume thử nghiệm đã được dọn sau khi kiểm tra.

Build kiểm tra bằng các tệp giả xác nhận `.dockerignore` bỏ cấu hình cục bộ, môi trường ảo, Git, cache Python, SQLite và thư mục test, đồng thời giữ tệp JSON demo.

Chạy `python -m pytest -q -p no:cacheprovider` trong image với checkout gắn ở chế độ chỉ đọc. Kết quả `706 passed, 1 warning` trên Python 3.12. Cảnh báo deprecation đến từ Starlette khi import `anyio.abc.BlockingPortal`.

Checker chính thức báo đạt cả 10 mục Dockerfile và `.dockerignore`. Tổng của nhánh riêng là `12 OK, 7 to fix`, gồm 5 mục Compose và 2 mục CI chờ ghép C3–C4.
