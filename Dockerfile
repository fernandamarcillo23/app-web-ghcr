FROM python:3.10-slim

LABEL org.opencontainers.image.source="https://github.com/fernandamarcillo23/app-web-ghcr"
LABEL org.opencontainers.image.description="Aplicación web Python con Flask - Tarea 6.1 GHCR"
LABEL org.opencontainers.image.licenses="MIT"

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY templates/ ./templates/

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
