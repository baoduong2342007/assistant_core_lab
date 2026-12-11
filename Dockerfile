FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# C1: Keep the dependency layer reusable when the API code changes.
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY pyproject.toml README.md ./
COPY src/ src/
COPY data/ data/
RUN pip install --no-cache-dir --no-deps .

RUN useradd --create-home appuser && mkdir -p /data && chown appuser /data
USER appuser

ENV ASSISTANT_DATA_DIR=/app/data \
    DATABASE_URL=sqlite:////data/assistant.db

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s \
    CMD python -c "import sys, urllib.request; sys.exit(urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2).status != 200)"

# C2: Start the API factory and listen on the container's network interface.
CMD ["uvicorn", "assistant_api.main:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000"]
