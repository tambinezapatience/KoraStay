#!/usr/bin/env bash
set -Eeuo pipefail

# Start KoraStay's local PostgreSQL and Redis dependencies, then run Django.
BACKEND_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "${BACKEND_DIR}/.." && pwd)"
ENV_FILE="${REPO_ROOT}/.env"

if ! command -v docker >/dev/null 2>&1; then
    echo "ERROR: Docker is required. Install/start Docker Engine first." >&2
    exit 1
fi

if [[ ! -f "${ENV_FILE}" ]]; then
    echo "ERROR: ${ENV_FILE} is missing." >&2
    echo "Create it from .env.example and set local development values." >&2
    exit 1
fi

if [[ -x "${BACKEND_DIR}/.venv/bin/python" ]]; then
    PYTHON="${BACKEND_DIR}/.venv/bin/python"
elif command -v python >/dev/null 2>&1; then
    PYTHON="$(command -v python)"
elif command -v python3 >/dev/null 2>&1; then
    PYTHON="$(command -v python3)"
else
    echo "ERROR: Python was not found. Activate the backend virtual environment." >&2
    exit 1
fi

echo "Starting KoraStay PostgreSQL and Redis..."
cd "${REPO_ROOT}"
docker compose up -d --wait db redis

echo "Loading local environment..."
set -a
# shellcheck disable=SC1091
source "${ENV_FILE}"
set +a

echo "Running Django checks and migrations..."
cd "${BACKEND_DIR}"
"${PYTHON}" manage.py check
"${PYTHON}" manage.py migrate --noinput

echo "Starting Django development server..."
exec "${PYTHON}" manage.py runserver "${DJANGO_RUNSERVER_ADDRESS:-127.0.0.1:8000}"
