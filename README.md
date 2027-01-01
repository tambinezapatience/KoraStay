# Kora Stay

Kora Stay is a multi-tenant hotel-management platform with a separately deployable AI service.

## Phase 0: local backend foundation

### Prerequisites

- Git
- Docker Engine and Docker Compose plugin
- Python 3.13 for running Django directly on the host (optional; Docker is sufficient)

### Clone and configure

```bash
git clone https://github.com/tambinezapatience/KoraStay.git
cd KoraStay
git checkout phase-0/backend-foundation
cp .env.example .env
```

The example credentials are for local development only. Change them for any shared or exposed environment. Never commit `.env` or provider secrets.

### Option A: run the complete stack with Docker (recommended)

```bash
docker compose config
docker compose up -d --build
docker compose ps
```

Docker Compose starts PostgreSQL 17 with pgvector, Redis 7, Django, FastAPI and a Celery worker. Django migrations run automatically before the API development server starts.

Open:

- Django API: http://localhost:8000
- Django liveness: http://localhost:8000/api/v1/health/live
- Django readiness (database and Redis): http://localhost:8000/api/v1/health/ready
- AI liveness: http://localhost:8001/health/live
- AI readiness: http://localhost:8001/health/ready
- FastAPI OpenAPI docs: http://localhost:8001/docs

Useful commands:

```bash
docker compose ps
docker compose logs -f api ai worker
docker compose exec api python manage.py check
docker compose exec api python manage.py migrate
docker compose down
```

PostgreSQL and Redis are published on loopback host ports 5433 and 6380 for optional native development. Inside Docker, services use Docker DNS names `db:5432` and `redis:6379`. This avoids conflicts with other projects using host ports 5432 and 6379.

### Option B: run Django directly on your host

Use this when you specifically want to execute `python manage.py runserver` from your terminal. Start only the database and Redis in Docker; their host ports are mapped to 5433 and 6380 to avoid conflicts with other projects.

From the repository root:

```bash
docker compose up -d db redis
cd backend
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Load the root environment file into the current shell, then run Django:

```bash
set -a
source ../.env
set +a

python manage.py check
python manage.py migrate
python manage.py runserver
```

**Important:** The Docker image uses Python 3.13, so use Python 3.13 for a matching host environment. Activate `backend/.venv` before running Django locally. Do not rely on operating-system global Python packages. The `dj-database-url` dependency is already declared in `backend/requirements.txt`; installing that file into the active virtual environment supplies the `dj_database_url` import used by Django settings.

To leave the virtual environment, run `deactivate`.

### Verify background and AI services

For the full Docker stack, inspect:

```bash
docker compose logs --tail=100 worker
docker compose logs --tail=100 ai
docker compose exec redis redis-cli ping
docker compose exec db pg_isready -U korastay -d korastay
```

### Stop services

```bash
docker compose down
```

This preserves named volumes. To permanently delete local database and Redis data as well, use `docker compose down -v` only when you intentionally want to reset all local data.

## Safety and scope

- This is a development foundation, not a production deployment configuration.
- Replace local placeholder credentials before exposing services beyond your machine.
- Never commit `.env`, provider keys, production data or secrets.
- Gemini and Groq credentials are not required in Phase 0; provider adapters and routing come later.
- The AI service does not connect directly to hotel business tables. Later AI workflows will use authenticated Django APIs and approved MCP tools.
- Use synthetic hotel and guest data only.
