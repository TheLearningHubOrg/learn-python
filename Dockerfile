# Bookshelf starter API (FastAPI on uvicorn). Build: docker build -t learn-python .

# ---- build: install pinned dependencies into an isolated virtualenv ---------
FROM python:3.14-slim AS build
ENV PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
WORKDIR /app
# Manifests first so the dependency layer is cached until requirements change.
COPY requirements.txt ./
RUN pip install -r requirements.txt

# ---- runtime: interpreter, venv and source only -----------------------------
FROM python:3.14-slim AS runtime
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH" \
    PORT=8000
RUN useradd --create-home --uid 10001 appuser
WORKDIR /app
COPY --from=build /opt/venv /opt/venv
COPY --chown=appuser:appuser app ./app
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD python -c "import os, urllib.request; urllib.request.urlopen(f'http://127.0.0.1:{os.environ[\"PORT\"]}/health').read()" || exit 1
# python -m app runs uvicorn on 0.0.0.0:$PORT (see app/__main__.py).
CMD ["python", "-m", "app"]
