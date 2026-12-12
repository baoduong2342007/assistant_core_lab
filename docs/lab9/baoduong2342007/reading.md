# H2 · Twelve-Factor App, yếu tố V (Build, release, run)

Ở bước build, Dockerfile đóng gói Python, các thư viện và Hello API thành image, rồi dùng tag `hello-api:1.0` để nhận diện bản sẽ chạy. Ở bước run, hai container khởi động từ cùng image đó với cổng host `8000` và `8001` được cấu hình khi gọi `docker run`, nên cả hai dùng cùng bản ứng dụng mà chỉ cần build một lần.

[Docker Learn](https://docs.docker.com/learn/paths/get-started-with-docker-containers/) · [GitHub Actions Quickstart](https://docs.github.com/en/actions/get-started/quickstart) · [Twelve-Factor V](https://12factor.net/build-release-run) · [Twelve-Factor X](https://12factor.net/dev-prod-parity)
