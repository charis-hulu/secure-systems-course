FROM python:3.11-slim

WORKDIR /app
COPY app/backend/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY app/backend /app

ENV PYTHONPATH=/app
EXPOSE 5000

RUN chmod +x /app/../infra/docker/entrypoint.sh || true
CMD ["python", "-m", "src.main"]
