# H2 · Trần Quốc Huy (`tqhuy0602`)

Dự án áp dụng yếu tố V của Twelve-Factor bằng cách đóng gói mã nguồn, phụ thuộc và dữ liệu demo vào image API trong bước `docker build`. Khi chạy, nhóm dùng lại image đó và truyền cấu hình triển khai như `LLM_PROVIDER` và `DATABASE_URL` qua biến môi trường để có thể đổi cấu hình mà không cần build lại.

[Docker Get Started](https://docs.docker.com/learn/paths/get-started-with-docker-containers/) · [GitHub Actions Quickstart](https://docs.github.com/en/actions/get-started/quickstart) · [Twelve-Factor V](https://12factor.net/build-release-run) · [Twelve-Factor X](https://12factor.net/dev-prod-parity)
