# Lab 09 · Phan Quỳnh Quyền (`pqquyenn`) — UI Image, Docker Compose & Verification

- **Nhánh:** `lab09/pqquyenn-compose` (từ base `main` SHA `0955e43866a355f223413552104dab0a8bcae812`, PR vào `integration/lab09`)
- **Phạm vi tệp phụ trách:** `Dockerfile.ui`, `requirements-ui.txt`, `compose.yaml`, `.env.example`, và minh chứng cá nhân tại `docs/lab9/pqquyenn/`
- **Reviewer:** Minh (`@luongnhatinh`)
- **Starter đối chiếu:** `CSC10014-at-fit-hcmus/public_materials@584e2d8bcbc882eaf462c623fdd31f356560af4d`
- **Môi trường kiểm thử:** Windows 11 + Docker Desktop (`Docker version 29.9.3, build 5457199`, `Docker Compose version v5.7.1`, `Server 29.9.3 linux/x86_64`)

---

## 1. Docker Pre-Flight & Warm-up D1–D4

Đã kiểm tra Docker Engine sẵn sàng:
- `docker --version` → `Docker version 29.9.3, build 5457199`
- `docker compose version` → `Docker Compose version v5.7.1`
- `docker run --rm hello-world` → `Hello from Docker!`

Xuất bản sao tạm của `practice/hello-docker/` từ nhánh `origin/integration/lab09` (PR warm-up #70 của Dương, commit `f624ec9`) ra thư mục ngoài repo để giữ nhánh `lab09/pqquyenn-compose` sạch và không xung đột merge:

```powershell
docker build --progress=plain -t hello-api:1.0 <scratch-hello-docker>
docker run -d --rm --name pqquyenn-hello-8000 -p 127.0.0.1:8000:8000 hello-api:1.0
docker run -d --rm --name pqquyenn-hello-8001 -p 127.0.0.1:8001:8000 hello-api:1.0
curl.exe -i -sS http://127.0.0.1:8000/hello/Lan
curl.exe -i -sS http://127.0.0.1:8001/hello/Lan
docker stop pqquyenn-hello-8000 pqquyenn-hello-8001
```

Cả hai container `pqquyenn-hello-8000` (`127.0.0.1:8000->8000/tcp`) và `pqquyenn-hello-8001` (`127.0.0.1:8001->8000/tcp`) chạy đồng thời và đều trả `HTTP/1.1 200 OK` với `{"message":"Hello, Lan!"}`.

![Kết quả GET /hello/Lan trên cổng 8000](hello-lan.png)

### Kết quả kiểm thử layer cache

| Thử nghiệm trên bản sao tạm | Hành vi BuildKit | Kết quả runtime |
| --- | --- | --- |
| Đổi lời chào thành `Xin chao, {name}!` và build `hello-api:1.1` | `[2/5] WORKDIR /app`, `[3/5] COPY requirements.txt .`, `[4/5] RUN pip install --no-cache-dir -r requirements.txt` đều `CACHED`; chỉ chạy lại `[5/5] COPY hello_api.py .` (`0.0s`). | `HTTP/1.1 200 OK`, `{"message":"Xin chao, Lan!"}` trên cổng `8001`. |
| Build lại `hello-api:1.1` không sửa tệp | Toàn bộ các bước `[2/5]`–`[5/5]` đều `CACHED`. | Export hoàn tất trong `0.1s`. |
| Thêm dòng comment vào `requirements.txt` và build `hello-api:1.1-nocache` | `[2/5] WORKDIR /app` vẫn `CACHED`; từ `[3/5] COPY requirements.txt .` trở xuống chạy lại (`pip install` mất `6.2s`). | Xác nhận lý do đặt `COPY requirements.txt` + `pip install` trước `COPY` mã nguồn. |

Đã dừng toàn bộ container warm-up trước khi chạy stack `assistant_core_lab` trên cổng `8000`.

---

## 2. Hoàn thiện C3 (`Dockerfile.ui`, `requirements-ui.txt`, `compose.yaml`, `.env.example`)

- **`requirements-ui.txt`:** Đối chiếu mã nguồn `ui/` của nhóm cho thấy `ui/api_client.py` import `BaseModel`, `Field`, `ValidationError` từ `pydantic` (bên cạnh `streamlit` trong `ui/app.py` và `httpx` trong `ui/api_client.py`). Vì vậy bổ sung `pydantic==2.9.2` (khớp phiên bản trong `requirements.txt`) cùng `streamlit==1.39.0` và `httpx==0.27.2`.
- **`Dockerfile.ui`:** Dùng `python:3.12-slim`, cài `requirements-ui.txt` với `--no-cache-dir` trước `COPY ui/ ui/` để tận dụng layer cache, chạy bằng user không phải root `appuser` (UID `1000`), đặt mặc định `ASSISTANT_API_URL=http://api:8000`, mở cổng `8501` và khởi chạy `streamlit run ui/app.py --server.address=0.0.0.0 --server.port=8501 --server.headless=true`.
- **`compose.yaml`:**
  - Service `api`: build từ `.` (`study-assistant-api:0.9`), nạp `env_file: .env`, ghi đè `DATABASE_URL: sqlite:////data/assistant.db`, map `8000:8000`, gắn named volume `assistant-data:/data`, cấu hình healthcheck gọi `http://127.0.0.1:8000/health`.
  - Service `ui`: build từ `Dockerfile.ui` (`study-assistant-ui:0.9`), cấu hình `ASSISTANT_API_URL: http://api:8000`, map `8501:8501`, đợi `api` qua `depends_on: api: condition: service_healthy`. Không gắn `env_file: .env` vào `ui` để hạn chế lộ khóa backend sang tầng giao diện.
- **`.env.example`:** Giữ đầy đủ các biến mẫu Lab 03–07 với giá trị placeholder (`LLM_PROVIDER=stub`, `API_ADMIN_KEY=change-me`, `SESSION_SALT=replace-with-a-private-stable-salt`, `LLM_API_KEY=` rỗng) và bổ sung chú thích Lab 09 về ghi đè `DATABASE_URL=sqlite:////data/assistant.db` cùng `ASSISTANT_API_URL=http://api:8000` trong Compose.

---

## 3. Kiểm chứng Compose, UI Chat & SQLite Persistence

Tạo thư mục tích hợp tạm (ghép `origin/integration/lab09@5674b7f` gồm `Dockerfile` và `.dockerignore` của Huy tại `8ed3a83` với 4 tệp trên nhánh `lab09/pqquyenn-compose`), tạo `.env` cục bộ từ `.env.example` với `LLM_PROVIDER=stub` và khóa demo cục bộ (đã che trong log), sau đó kiểm tra:

### 3.1. Build image UI độc lập & kiểm tra cấu hình Compose

```powershell
docker build -f Dockerfile.ui -t study-assistant-ui:0.9 .
docker run --rm study-assistant-ui:0.9 id
docker run --rm study-assistant-ui:0.9 python -c "import streamlit, httpx, pydantic; import ui.api_client, ui.logic; print('UI_IMPORTS_OK', ui.api_client.api_url())"
docker compose -p lab09-pqquyenn config --quiet
```

- `study-assistant-ui:0.9` build thành công (`exit 0`).
- `id` trả `uid=1000(appuser) gid=1000(appuser) groups=1000(appuser)`.
- Import smoke test trả `UI_IMPORTS_OK http://api:8000`.
- `docker compose config --quiet` trả `exit 0`.

### 3.2. Khởi chạy stack & kiểm tra `/health`

```powershell
docker compose -p lab09-pqquyenn up --build -d
docker compose -p lab09-pqquyenn ps
curl.exe -i -sS http://127.0.0.1:8000/health
curl.exe -i -sS http://127.0.0.1:8501/_stcore/health
```

- `api` đợi đến trạng thái `healthy` rồi `ui` mới khởi động (`depends_on: condition: service_healthy`).
- `docker compose ps`:
  - `lab09-pqquyenn-api-1`: `Up ... (healthy)`, `0.0.0.0:8000->8000/tcp` (`appuser`, `/data` thuộc quyền sở hữu `appuser`)
  - `lab09-pqquyenn-ui-1`: `Up ...`, `0.0.0.0:8501->8501/tcp` (`appuser`, `ASSISTANT_API_URL=http://api:8000`)
- `GET http://127.0.0.1:8000/health` → `HTTP/1.1 200 OK`, `{"status":"ok","version":"1.0.0"}`.
- `GET http://127.0.0.1:8501/_stcore/health` → `HTTP/1.1 200 OK`, `ok`.

### 3.3. Thử chat từ Streamlit UI & lưu feedback qua lần khởi động lại

Mở `http://127.0.0.1:8501` trên trình duyệt (không có cảnh báo offline), chọn câu mẫu `"Tuition for 18 credits and 2 retake"`, nhận câu trả lời `"Your tuition is 9,450,000 VND."`, bấm `👍 Helpful` và thấy thông báo `"Thanks for your feedback!"`.

![Streamlit UI trả lời câu hỏi và lưu feedback trong Compose](ui-chat.png)

Kiểm tra lưu trữ SQLite trên named volume `assistant-data:/data` qua lần `down` → `up -d` (khóa admin đã che thành `<LOCAL_DEMO_ADMIN_KEY>`):

```powershell
# Không gửi khóa admin -> phải bị từ chối 401
curl.exe -sS -o NUL -w "HTTP %{http_code}`n" http://127.0.0.1:8000/v1/feedback
# Trước khi restart
curl.exe -sS -H "X-API-Key: <LOCAL_DEMO_ADMIN_KEY>" http://127.0.0.1:8000/v1/feedback
curl.exe -sS -H "X-API-Key: <LOCAL_DEMO_ADMIN_KEY>" http://127.0.0.1:8000/v1/stats

# Dừng container nhưng GIỮ named volume (không dùng -v)
docker compose -p lab09-pqquyenn down
docker compose -p lab09-pqquyenn up -d

# Sau khi restart -> xác nhận cùng request_id vẫn còn
curl.exe -sS -H "X-API-Key: <LOCAL_DEMO_ADMIN_KEY>" http://127.0.0.1:8000/v1/feedback
curl.exe -sS -H "X-API-Key: <LOCAL_DEMO_ADMIN_KEY>" http://127.0.0.1:8000/v1/stats
```

- Không có khóa: `HTTP 401`.
- Trước restart: `[{"request_id":"5a2ebc91cd7f","rating":1,"comment":null,"id":1,"created_at":"2026-12-12T02:18:13.866913"}]` và `/v1/stats` trả `[{"intent":"fee","requests":1,"avg_latency_ms":0.8,"unresolved":0}]`.
- Sau `docker compose down` → `docker compose up -d`: `GET /v1/feedback` và `GET /v1/stats` trả về **y hệt** bản ghi `request_id: "5a2ebc91cd7f"` (`id: 1`, `rating: 1`).
- Đã dọn stack và volume thử nghiệm sau khi kiểm chứng (`docker compose -p lab09-pqquyenn down -v`).

---

## 4. Hướng dẫn bàn giao cho Bảo (`@simble2k`) xác minh độc lập

1. **Cấu hình `.env` cục bộ (stub + khóa admin riêng cho demo):**
   - Sao chép mẫu: `cp .env.example .env` (PowerShell: `Copy-Item .env.example .env`).
   - Giữ `LLM_PROVIDER=stub`, `ASSISTANT_DATA_DIR=data`, `KB_DIR=data/kb`.
   - Đổi `API_ADMIN_KEY` và `SESSION_SALT` thành giá trị cục bộ bất kỳ của máy kiểm thử (không commit `.env`, che khóa trong ảnh chụp và log).
   - Không cần sửa `DATABASE_URL` cho Compose vì `compose.yaml` đã ghi đè `DATABASE_URL=sqlite:////data/assistant.db` trên named volume `assistant-data:/data`.
2. **Lệnh khởi chạy stack:**
   ```powershell
   docker compose config --quiet
   docker compose up --build -d
   docker compose ps
   curl.exe -fsS http://127.0.0.1:8000/health
   ```
   (Nếu chạy chung máy, thêm `-p lab09-simble2k`.)
3. **Câu hỏi mẫu trên UI (`http://localhost:8501`):**
   - `"Tuition for 18 credits and 2 retake"` → kỳ vọng `"Your tuition is 9,450,000 VND."`
   - Hoặc các câu mẫu sẵn ở thanh bên: `"Can I register my thesis with 118 credits?"`, `"Where is the library?"`, `"I lost my student card"`.
   - Sau khi có câu trả lời, bấm `👍 Helpful` hoặc `👎 Not helpful` để ghi feedback.
4. **Vị trí xem feedback và kiểm tra dữ liệu qua restart:**
   - Endpoint xem feedback: `GET http://127.0.0.1:8000/v1/feedback` (và thống kê tại `GET http://127.0.0.1:8000/v1/stats`), truyền header `-H "X-API-Key: <LOCAL_DEMO_ADMIN_KEY>"` (hoặc `X-Admin-Key`).
   - Ghi lại `request_id` vừa tạo, chạy `docker compose down` (**không** thêm `-v`), rồi `docker compose up -d`, đợi `api` báo `healthy` và gọi lại `GET http://127.0.0.1:8000/v1/feedback` để xác nhận `request_id` cũ vẫn còn.
5. **SHA bàn giao:** Dùng SHA của PR `lab09/pqquyenn-compose` (khi ghép cùng `integration/lab09` đã có PR #70, #71, #72) hoặc SHA của `integration/lab09` ngay sau khi PR này và PR #73 của Minh được ghép.

---

## 5. Kết quả Checker, Lint và Test

- **`scripts/check_lab9.py` (từ starter `584e2d8` / PR #73 của Minh):**
  - Trên nhánh `lab09/pqquyenn-compose` riêng lẻ: đạt đủ **5/5** mục Compose (`compose has an 'api' service`, `compose has a 'ui' service`, `ui talks to http://api:8000`, `api reads secrets from .env`, `database on a named volume`); tổng `8 OK, 11 to fix` (11 mục còn lại thuộc `Dockerfile`/`.dockerignore` đã có trên `integration/lab09` và `ci.yml` ở PR #73).
  - Trên bản tích hợp tạm ghép đủ `integration/lab09` + nhánh Quyền + PR #73 của Minh: **`19 OK, 0 to fix`** (`exit 0`).
- **Ruff:** `ruff check .` (`All checks passed!`), `ruff format --check .` (`104 files already formatted`), `ruff check --select BLE .` (`All checks passed!`).
- **Pytest:** `pytest -q` → **`706 passed, 1 warning in 31.75s`**.

## 6. Ghi chú sử dụng AI

Đã dùng Antigravity (Gemini) để đối chiếu phụ thuộc `ui/` với starter Lab 09, soạn `Dockerfile.ui`, `requirements-ui.txt`, `compose.yaml`, `.env.example`, tài liệu minh chứng và chạy kiểm chứng trực tiếp trên Docker Desktop, trình duyệt và pytest. Mọi kết quả lệnh, ảnh chụp và mã phản hồi đều được kiểm tra trực tiếp sau khi chạy.
