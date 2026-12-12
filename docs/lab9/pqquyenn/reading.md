# H2 · Phan Quỳnh Quyền (`pqquyenn`) — Twelve-Factor App, yếu tố X (Dev/prod parity)

Dự án áp dụng yếu tố X (Dev/prod parity) của Twelve-Factor App bằng cách đóng gói API (`Dockerfile`) và Streamlit UI (`Dockerfile.ui`) vào các image Python 3.12 cố định phiên bản phụ thuộc rồi kết nối chúng qua `compose.yaml` cùng named volume SQLite `assistant-data:/data`. Nhờ cùng một cấu hình container và quy ước biến môi trường mẫu từ `.env.example`, stack chạy trên máy cá nhân khi kiểm thử độc lập gần như đồng nhất với bản build và smoke test trong job `docker` của GitHub Actions, giảm thiểu lỗi lệch môi trường.

[Docker Get Started](https://docs.docker.com/learn/paths/get-started-with-docker-containers/) · [GitHub Actions Quickstart](https://docs.github.com/en/actions/get-started/quickstart) · [Twelve-Factor V](https://12factor.net/build-release-run) · [Twelve-Factor X](https://12factor.net/dev-prod-parity)
