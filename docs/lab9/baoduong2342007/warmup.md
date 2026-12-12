# Lab 09 · D1–D4

`practice/hello-docker/` dùng starter của môn tại `584e2d8`. Dockerfile dùng `python:3.12-slim`, cài phụ thuộc từ `requirements.txt` trước khi chép `hello_api.py` và khởi động Uvicorn ở `0.0.0.0:8000`. [Starter](https://github.com/CSC10014-at-fit-hcmus/public_materials/tree/584e2d8bcbc882eaf462c623fdd31f356560af4d/lab09/practice/hello-docker)

## Chạy từ repo root

```sh
docker build -t hello-api:1.0 practice/hello-docker
docker run -d --rm --name lab09-hello-8000 -p 127.0.0.1:8000:8000 hello-api:1.0
docker run -d --rm --name lab09-hello-8001 -p 127.0.0.1:8001:8000 hello-api:1.0
curl -fsS http://127.0.0.1:8000/hello/Lan
curl -fsS http://127.0.0.1:8001/hello/Lan
docker stop lab09-hello-8000 lab09-hello-8001
```

Trong PowerShell có thể dùng `curl.exe` cho hai lệnh HTTP. Mỗi container của `hello-api:1.0` trả HTTP 200 với `{"message":"Hello, Lan!"}`. Ảnh được chụp khi container ở cổng `8000` đang chạy. [Ảnh trình duyệt](hello-lan.png) · [Output Docker và HTTP](warmup-output.txt)

## Bài thử cache

| Thay đổi trên bản sao dùng thử | Kết quả |
| --- | --- |
| Sửa lời chào và build `hello-api:1.1` | Layer cài thư viện lấy từ cache, layer chép code build lại. HTTP 200 với `{"message":"Xin chào, Lan!"}` trên cổng `8001`. |
| Build lại `hello-api:1.1` với cùng đầu vào | Các bước `WORKDIR`, chép phụ thuộc, cài phụ thuộc và chép code đều báo `CACHED`. |
| Thêm một comment vào `requirements.txt` | Docker chép lại danh sách phụ thuộc, chạy lại `pip install` và chép lại code vì đầu vào của layer phụ thuộc đã đổi. |

Đã dừng các container warm-up sau khi kiểm tra. Xem [H2](reading.md) và [bàn giao tích hợp](integration.md).

## CI của PR warm-up

Foundation trên Python 3.10 và 3.12 đều xanh ở commit warm-up `f624ec9`. [Ảnh kết quả](foundation.png) · [Lượt chạy trên GitHub](https://github.com/baoduong2342007/assistant_core_lab/actions/runs/47835584160)
