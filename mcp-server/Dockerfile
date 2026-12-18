FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY server.py tools.json ./
RUN useradd --create-home mcp
USER mcp
EXPOSE 8000
# Listens on every address inside the container, so it needs OAuth (MCP_OAUTH_ISSUER and MCP_PUBLIC_URL)
# or, behind an authenticating proxy, MCP_ALLOW_UNAUTHENTICATED=1. Without either it refuses to start.
CMD ["python", "server.py", "--transport", "http", "--host", "0.0.0.0", "--port", "8000"]
