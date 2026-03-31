# Multi-stage Docker build
# Oscar Edinburgh Multi-Cloud DevOps POC

FROM python:3.11-slim AS builder

WORKDIR /app

COPY scripts/requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

COPY scripts/ ./scripts/

FROM python:3.11-slim

RUN groupadd -r appuser && useradd -r -g appuser -d /app -s /sbin/nologin appuser

WORKDIR /app

COPY --from=builder /install /usr/local
COPY --from=builder /app/scripts/ ./scripts/

RUN chown -R appuser:appuser /app

USER appuser

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/health')" || exit 1

ENTRYPOINT ["python", "scripts/health_check.py"]
CMD ["--provider", "all", "--port", "8080"]
