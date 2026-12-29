FROM python:3.13-slim-trixie

WORKDIR /app
ENV PYTHONUNBUFFERED=1

RUN pip install --no-cache-dir uv

COPY pyproject.toml uv.lock README.md ./
RUN uv sync --locked --no-dev --no-install-project

COPY src ./src
RUN uv sync --locked --no-dev

RUN useradd --create-home veilleur && mkdir -p data/tableau && chown -R veilleur data
USER veilleur

CMD ["/app/.venv/bin/veilleur"]