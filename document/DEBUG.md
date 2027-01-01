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
