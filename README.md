# Kora Stay

Kora Stay is a multi-tenant hotel-management platform with a separate AI service.

## Phase 0: local backend foundation

### Prerequisites
- Git
- Docker Engine and Docker Compose plugin

### Start

```bash
git clone https://github.com/tambinezapatience/KoraStay.git
cd KoraStay
git checkout phase-0/backend-foundation
cp .env.example .env
docker compose up --build
```

The initial startup creates PostgreSQL, enables pgvector, applies Django migrations, and starts Django, FastAPI, Redis and a Celery worker.

### Verify

- Django liveness: http://localhost:8000/api/v1/health/live
- Django readiness (PostgreSQL + Redis): http://localhost:8000/api/v1/health/ready
- AI liveness: http://localhost:8001/health/live
- AI readiness: http://localhost:8001/health/ready
- FastAPI OpenAPI docs: http://localhost:8001/docs

Inspect services with `docker compose ps`; follow logs with `docker compose logs -f api ai worker`.

### Stop

```bash
docker compose down
```

To also delete local database and Redis volumes, run `docker compose down -v`. This permanently deletes local development data.

## Safety

- This is a development foundation, not production deployment configuration.
- The values in `.env.example` are local-only placeholders. Change them before exposing services beyond your machine.
- Never commit `.env`, provider keys, production data or secrets.
- Gemini and Groq credentials are not required in Phase 0; provider adapters and routing come later.
- The AI service does not connect directly to hotel business tables. Later AI workflows will use authenticated Django APIs and approved MCP tools.
- Use synthetic hotel and guest data only.
