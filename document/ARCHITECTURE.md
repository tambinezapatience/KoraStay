# System Architecture

## 1. Architectural goals

Kora Stay is a multi-tenant hotel-management SaaS. The architecture prioritizes secure tenant isolation, reliable hotel operations, controlled AI execution and maintainable delivery.

Use a modular monolith for the core business platform and one independently deployable AI service. Do not split the core into microservices without a documented need and approval.

## 2. Technology baseline

| Concern | Baseline |
|---|---|
| Core language | Python |
| Core application | Django |
| REST API | Django Ninja |
| AI service | FastAPI |
| Primary database | PostgreSQL |
| Vector extension | pgvector |
| Cache and coordination | Redis |
| Background jobs | Celery |
| LLM | Google Gemini API |
| Agent orchestration | LangGraph |
| Tool interoperability | MCP |
| Deployment | Docker / Docker Compose |
| Testing | pytest and relevant framework test utilities |
| Object storage | Private S3-compatible storage |

Check supported versions and compatibility before pinning dependencies.

## 3. Logical architecture

```text
Staff / Admin UI / Authorized Client
                |
          HTTPS / API
                |
     Django + Django Ninja
     (business source of truth)
       |       |        |
   PostgreSQL Redis   Celery
   + pgvector          workers
       |
 Authorized service/tool boundary
       |
 FastAPI AI service
       |
 LangGraph Supervisor
       |
 Specialist agents
       |
 Gemini provider adapter
       |
 Allowlisted MCP tools
       |
 Django-authorized business operations
```

The AI service may store its own operational metadata if explicitly designed, but it must not connect directly to production business tables to retrieve or mutate hotel records.

## 4. Service responsibilities

### Django core
- Owns business rules and authoritative hotel data.
- Enforces authentication, tenant context and permissions.
- Provides transactional operations and versioned API contracts.
- Publishes business events and schedules background work.
- Applies tenant-aware database access and audit logging.

### FastAPI AI service
- Exposes authenticated AI interaction endpoints.
- Coordinates agent workflows with LangGraph.
- Uses a model-provider abstraction with Gemini as the initial provider.
- Invokes explicitly registered tools through secure service boundaries.
- Tracks execution state, approval requests and outcomes.
- Does not bypass Django authorization.

### PostgreSQL
- Authoritative relational storage.
- Tenant-aware constraints and indexes.
- PostgreSQL Row-Level Security as defense in depth.
- pgvector for embeddings where appropriate.

### Redis and Celery
- Redis supports caching, transient coordination and Celery broker/result use as configured.
- Celery performs long-running and retryable asynchronous tasks.
- Jobs must be idempotent where possible and tenant context must be explicit.

## 5. Trust boundaries

- Browser/client input is untrusted.
- Uploaded documents and retrieved text are untrusted content.
- LLM output is untrusted and must be schema-validated.
- MCP tool arguments are untrusted and require validation and authorization.
- Tenant IDs proposed by an LLM or supplied by a client are never authoritative.
- Secrets are loaded from a secret manager or environment and never passed into prompts.

## 6. Tenant isolation

Every tenant-owned record carries an explicit tenant relationship. Derive active tenant from authenticated user membership. Enforce tenant scope in service/query layers and use PostgreSQL RLS as an additional barrier. Use tenant-aware foreign keys and constraints where practical. Set and clear database tenant context safely per transaction/connection. Test cross-tenant reads, writes, joins, exports, caches, background jobs, search and AI retrieval.

## 7. AI and RAG flow

1. Authenticate the user and establish authorized tenant context.
2. Classify the request and identify permitted workflow.
3. Retrieve knowledge only after tenant and visibility filtering.
4. Pass minimum necessary context to Gemini.
5. Validate structured model output.
6. For tool calls, validate schema and authorize the actual user/action.
7. Apply approval policy before sensitive execution.
8. Execute via authorized Django services/MCP.
9. Persist audit and execution records.
10. Return verified outcome and citations where relevant.

## 8. Operational requirements

- Use structured logs with request and correlation IDs.
- Never log passwords, tokens, full payment details or unnecessary guest data.
- Apply timeouts, bounded retries and circuit-breaking where justified.
- Health checks distinguish liveness from dependency readiness.
- Backups must include database and object storage recovery procedures.
- Define migration, rollback and deployment procedures before production.

## 9. Architecture decision process

Document significant decisions, alternatives and consequences. Do not introduce another database, queue, framework, service or AI provider without explaining why it is needed and obtaining project-owner approval.
