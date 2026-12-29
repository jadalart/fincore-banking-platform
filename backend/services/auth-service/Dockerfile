
FROM python:3.12-slim

WORKDIR /app

COPY services/auth-service/requirements.txt ./requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

RUN groupadd --system appgroup && \
    useradd --system --gid appgroup --create-home appuser

COPY --chown=appuser:appgroup services/auth-service/app/ ./app/
COPY --chown=appuser:appgroup shared/ ./shared/

USER appuser

EXPOSE 8001

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8001/health', timeout=3)"

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
