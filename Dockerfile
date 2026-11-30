FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8000

WORKDIR /app

RUN addgroup --system agricore && adduser --system --ingroup agricore agricore

COPY pyproject.toml README.md ./
COPY src ./src

RUN pip install --upgrade pip && pip install ".[postgres]"

RUN mkdir -p /app/data/uploads && chown -R agricore:agricore /app

USER agricore

EXPOSE 8000

CMD ["sh", "-c", "uvicorn agricore.web.app:create_app --factory --host 0.0.0.0 --port ${PORT:-8000}"]
