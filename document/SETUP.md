# Development Setup

## 1. Prerequisites

- Git.
- Python 3.13.
- Docker Engine and the Docker Compose plugin.
- A code editor with Python support.
- Access to the Kora Stay GitHub repository.

## 2. Clone and configure

```bash
git clone https://github.com/tambinezapatience/KoraStay.git
cd KoraStay
cp .env.example .env
```

Edit `.env` and set local-only values. Never commit real credentials or production secrets.

## 3. Install backend dependencies

```bash
cd backend
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Start the local development environment

From the `backend` directory, run:

```bash
bash ./dev.sh
```

The script:
1. Starts only the KoraStay PostgreSQL and Redis Compose services.
2. Waits until both services pass their health checks.
3. Loads the repository-root `.env`.
4. Runs Django system checks and database migrations.
5. Starts the Django development server at `http://127.0.0.1:8000`.

The script uses the existing Compose volumes. It does not remove data or stop unrelated containers. Keep this process running while developing.

To run Django commands manually instead, first start the dependencies from the repository root:

```bash
docker compose up -d --wait db redis
```

Then, from `backend`:

```bash
source .venv/bin/activate
set -a
source ../.env
set +a
python manage.py check
python manage.py migrate
python manage.py runserver
```

## 5. Host and container connection addresses

Native Django processes use the host-published ports:

- PostgreSQL: `127.0.0.1:5433`.
- Redis: `127.0.0.1:6380`.

The committed `.env.example` contains these host URLs. Inside Docker Compose, services must use Docker DNS instead:

- PostgreSQL: `db:5432`.
- Redis: `redis:6379`.

Do not use host-published ports for service-to-service communication inside the Compose network.

## 6. Verify the environment

From the repository root:

```bash
docker compose ps
docker compose port db 5432
docker compose port redis 6379
```

From `backend`, with the virtual environment active and `.env` loaded:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate --check
pytest -q
```

The API and AI service health endpoints are available when their respective services are running:
- API: `http://127.0.0.1:8000/api/v1/health/ready`
- AI service: `http://127.0.0.1:8001/health/ready`

## 7. Local data and safety

Use synthetic hotel, employee and guest data only. Do not import production personal data into local development. Do not commit database volumes, uploaded documents, credentials, tokens, dumps or logs.

## 8. Troubleshooting

Use [DEBUG.md](DEBUG.md) for systematic investigation. A PostgreSQL `connection refused` error on port 5433 means the host cannot reach the database listener. Confirm Docker is running and start the database with `docker compose up -d --wait db redis`. Do not delete volumes or stop unrelated containers as a workaround.

## 9. AI provider configuration

The environment supports both Gemini and Groq through platform-managed secrets and placeholders only in the environment template. Never commit real credentials or expose provider keys to tenant administrators or frontend applications.

## 10. Tenant branding and AI development fixtures

Store tenant branding assets in private S3-compatible storage with tenant-authorized access. Local fixtures should create at least two synthetic tenants with distinct branding, branches, users and AI contexts to verify isolation. Never use real guest data or real tenant documents in local fixtures.
