FROM mcr.microsoft.com/devcontainers/python:3.11

RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      libpq-dev build-essential postgresql-client redis-tools curl \
 && rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip
WORKDIR /workspace
COPY pyproject.toml .
RUN pip install -e ".[dev]" || true
USER vscode
