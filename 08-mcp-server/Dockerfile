# Use official Python lightweight image
FROM python:3.12-slim

WORKDIR /app

# Install pinned dependencies (same pins as the inline metadata in server.py)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY server.py .

# Cloud Run sets PORT; when PORT is set, server.py serves Streamable HTTP at /mcp
ENV PORT=8080
EXPOSE 8080

CMD ["python", "server.py"]
