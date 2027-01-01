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

DB_BINDING="$(docker compose port db 5432)"
REDIS_BINDING="$(docker compose port redis 6379)"
if [[ "${DB_BINDING}" != *":5433" ]]; then
    echo "ERROR: PostgreSQL is not published on host port 5433." >&2
    echo "Update docker-compose.yml from origin/phase-0/backend-foundation and retry." >&2
    exit 1
fi
if [[ "${REDIS_BINDING}" != *":6380" ]]; then
    echo "ERROR: Redis is not published on host port 6380." >&2
    echo "Update docker-compose.yml from origin/phase-0/backend-foundation and retry." >&2
    exit 1
fi

echo "Loading local environment..."
set -a
# shellcheck disable=SC1091
source "${ENV_FILE}"
set +a

echo "Running Django checks and migrations..."
cd "${BACKEND_DIR}"
"${PYTHON}" manage.py check
"${PYTHON}" manage.py migrate --noinput

RUNSERVER_ADDRESS="${DJANGO_RUNSERVER_ADDRESS:-127.0.0.1:8000}"
RUNSERVER_PORT="${RUNSERVER_ADDRESS##*:}"

if ! [[ "${RUNSERVER_PORT}" =~ ^[0-9]+$ ]]; then
    echo "ERROR: Cannot determine Django port from ${RUNSERVER_ADDRESS}." >&2
    exit 1
fi

echo "Checking Django port ${RUNSERVER_PORT}..."
if ! command -v ss >/dev/null 2>&1; then
    echo "ERROR: The 'ss' command is required to identify processes using ports." >&2
    exit 1
fi

PORT_PIDS="$(ss -H -ltnp "sport = :${RUNSERVER_PORT}" 2>/dev/null | grep -oE 'pid=[0-9]+' | cut -d= -f2 | sort -u || true)"
if [[ -n "${PORT_PIDS}" ]]; then
    echo "Port ${RUNSERVER_PORT} is busy. Stopping the process(es) using it..."
    while IFS= read -r PID; do
        [[ -n "${PID}" ]] || continue
        if [[ "${PID}" != "$" ]]; then
            kill -TERM "${PID}" 2>/dev/null || true
        fi
    done <<< "${PORT_PIDS}"

    for _ in {1..5}; do
        sleep 1
        REMAINING_PIDS="$(ss -H -ltnp "sport = :${RUNSERVER_PORT}" 2>/dev/null | grep -oE 'pid=[0-9]+' | cut -d= -f2 | sort -u || true)"
        [[ -z "${REMAINING_PIDS}" ]] && break
        while IFS= read -r PID; do
            [[ -n "${PID}" ]] || continue
            if [[ "${PID}" != "$" ]]; then
                kill -KILL "${PID}" 2>/dev/null || true
            fi
        done <<< "${REMAINING_PIDS}"
    done
fi

if ss -H -ltn "sport = :${RUNSERVER_PORT}" | grep -q .; then
    echo "ERROR: Port ${RUNSERVER_PORT} is still in use; Django cannot start." >&2
    exit 1
fi

echo "Starting Django development server on ${RUNSERVER_ADDRESS}..."
exec "${PYTHON}" manage.py runserver "${RUNSERVER_ADDRESS}"
