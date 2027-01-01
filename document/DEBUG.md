# Debugging and Troubleshooting Guide

## 1. Purpose

Use this guide to investigate Kora Stay defects systematically across the API, database, Redis, Celery, AI service, agents, MCP tools and deployment environment.

## 2. Debugging principles

- Reproduce before changing code.
- Inspect relevant source, configuration and logs first.
- Identify the failing boundary and smallest reproducible case.
- Protect tenant data and secrets throughout investigation.
- Prefer root-cause fixes over symptom suppression.
- Add a regression test for every confirmed defect.
- Do not claim resolution until the original reproduction and relevant tests pass.

## 3. Standard investigation workflow

1. Capture expected behavior and actual behavior.
2. Record environment, branch, commit, timestamp and correlation/request ID.
3. Record exact steps and sanitized input.
4. Inspect application logs and dependency health.
5. Trace the request across Django, database, Redis/Celery and AI/MCP boundaries as applicable.
6. Check recent changes, configuration and migrations.
7. Form a testable root-cause hypothesis.
8. Reproduce with a focused test or safe local environment.
9. Implement the smallest safe correction.
10. Run regression, authorization and tenant-isolation tests.
11. Document root cause, fix, verification and remaining risk.

## 4. Common failure areas

### Django API
Check route registration, request schema validation, authentication middleware, tenant resolution, permission checks, transaction boundaries and exception mapping.

### PostgreSQL
Check connection settings, migration state, constraints, locks, query plans and database role. For RLS issues, verify the actual runtime role and tenant context. Do not test only as a superuser or table owner.

### Redis and Celery
Check Redis availability, broker/result configuration, worker startup, queue routing, task registration, serialization, retries and idempotency. Ensure tasks establish tenant context independently.

### FastAPI AI service
Check service health, internal authentication, request validation, timeouts, provider configuration and correlation IDs. Verify it is not querying production business tables directly.

### Gemini and LangGraph
Check provider availability, quota, model configuration, token limits, structured-output validation, recursion bounds and state transitions. Treat model output as untrusted.

### MCP tools
Check tool registration, schema validation, identity propagation, tenant membership, permission re-check, approval state, timeout, idempotency and audit outcome.

### RAG and document processing
Check file validation, extraction errors, document version, chunk metadata, embedding model/dimensions, index state and tenant/visibility filters applied before retrieval. Inspect citations against the original source.

### Docker and deployment
Check container status, environment variables, port bindings, volumes, health checks, network names, image versions and startup order. Never print secret values while debugging.

## 5. Security incident handling

For suspected cross-tenant exposure, credential compromise or unauthorized execution:
- Stop or contain the affected workflow safely.
- Preserve relevant sanitized logs and audit records.
- Revoke compromised credentials where appropriate.
- Notify the responsible project/security owner.
- Assess affected tenants and data.
- Follow the approved incident response and applicable notification obligations.
- Do not delete evidence or conceal the incident.

## 6. Defect report template

```text
Title:
Environment:
Branch / commit:
Severity:
Expected behavior:
Actual behavior:
Reproduction steps:
Sanitized input:
Request / correlation ID:
Relevant logs:
Affected tenant scope:
Root cause:
Fix:
Regression tests:
Verification results:
Remaining risks:
```

## 7. Completion criteria

A bug is resolved only when the root cause is understood, a regression test exists, relevant tests pass, security boundaries remain intact and documentation is updated where necessary.


## 8. PostgreSQL connection refused during native Django development

### Symptom

Django raises a `psycopg.OperationalError` with `connection to server at "127.0.0.1", port 5433 failed: Connection refused`.

### Root cause

The native Django process is configured to connect to the host-published PostgreSQL port `127.0.0.1:5433`. This error means no process is accepting connections on that address and port. It is not a PostgreSQL password or Django migration error. The usual cause is that the Kora Stay PostgreSQL container is stopped, or the local Compose file does not publish the host port.

### Correct recovery

Run these commands from the repository root (the directory containing `docker-compose.yml`):

```bash
docker compose config
docker compose up -d db redis
docker compose ps
docker compose port db 5432
docker compose port redis 6379
```

The published ports must resolve to `127.0.0.1:5433` for PostgreSQL and `127.0.0.1:6380` for Redis. If either port is missing, update the local Compose file from the project's current branch before recreating the services. Do not stop or remove unrelated containers and do not delete named volumes.

Once the database and Redis containers are healthy, run Django from the backend directory:

```bash
cd backend
source .venv/bin/activate
set -a
source ../.env
set +a
python manage.py check
python manage.py migrate
python manage.py runserver
```

For native Django development, the root `.env` must use the host URLs:

- `DATABASE_URL=postgresql://korastay:local-development-only@127.0.0.1:5433/korastay`
- `REDIS_URL=redis://127.0.0.1:6380/0`
- `CELERY_BROKER_URL=redis://127.0.0.1:6380/1`
- `CELERY_RESULT_BACKEND=redis://127.0.0.1:6380/2`

Inside Docker containers, use Compose service DNS instead: `db:5432` and `redis:6379`. Never use the host-published ports from one Compose container to reach another service in the same Compose network.

If startup still fails, inspect only the relevant Kora Stay services with `docker compose logs --tail=100 db redis`. Do not run `docker compose down -v`, remove volumes, or alter credentials as a connection-refused workaround.

### Regression coverage

The Phase 0 GitHub Actions workflow starts isolated PostgreSQL and Redis services, runs Django checks, verifies migration consistency, applies migrations and executes backend tests. It also runs the AI service tests independently.
