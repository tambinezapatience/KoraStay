# Kora Stay Backend Delivery Roadmap

## Delivery rules

Develop Kora Stay in ordered, testable phases. Each phase must have an implementation plan, code review, automated tests, security review where applicable, and an explicit owner-approved exit gate. Do not mark a phase complete merely because code was generated. Record scope changes and architecture decisions.

**Phase 0 is the original setup phase and remains unchanged.** The additional phases extend the roadmap through Phase 10; they do not renumber or replace Phase 0.

## Phase 0 — Backend setup

Python environment; Django and Django Ninja initialization; separate FastAPI AI skeleton; PostgreSQL/pgvector; Redis; Celery; Docker Compose; environment/secrets template; initial health checks.

**Exit gate:** reproducible environment, services and connectivity verified, baseline tests pass, no secrets committed.

## Phase 1 — Core architecture and application foundation

**Objective:** turn the Phase 0 skeleton into a tested, maintainable platform foundation without replacing working setup, changing established service entry points, or implementing Phase 2 hotel identity and authorization prematurely.

### 1. Mandatory compatibility and change-control rules

- Start with a repository audit: inspect the current Django apps, URL configuration, settings, migrations, Docker Compose services/networks, environment variables, AI service routes, tests and CI before changing files.
- Treat the current branch's code and committed migrations as the baseline. Extend them; do not regenerate the project, replace settings wholesale, rename services, move established modules, or delete existing endpoints.
- Preserve Phase 0 and its setup behavior. Keep the existing Django project package `backend/config`, the existing `backend/core` app, the FastAPI entry point `ai_service/app/main.py`, and current health route paths unless an approved migration plan proves a change is necessary.
- Keep the Django API base path `/api/v1/` and the existing AI health paths. Add routers beneath the established prefixes; do not create a second competing API instance or duplicate route registration.
- Do not rewrite, delete, squash or silently edit already-applied migrations. Generate additive migrations, inspect them, and test both a fresh database and an upgrade from the current Phase 0 schema.
- Do not introduce another database, message broker, web framework, tenant model, storage product or provider SDK without a documented decision and project-owner approval.
- Make changes in small, reviewable commits. Run targeted tests after each boundary change and the full regression suite before the exit gate.

### 2. Django modular architecture and boundaries

**Deliverables**
- Keep Django as the authoritative owner of hotel business data and business rules.
- Define bounded Django app responsibilities and dependency direction. Retain `core` for existing platform/core functionality; create a new Django app only when it owns a distinct domain or infrastructure responsibility.
- Separate HTTP routing/schemas, application services, domain rules and persistence concerns. Use service functions for transactional use cases and selectors/query functions for reads; do not add a generic repository layer that merely duplicates Django ORM.
- Keep cross-app imports one-directional and avoid circular imports. External integrations must sit behind adapters.
- Register each app, URL router, task module and signal explicitly and test startup/import behavior.
- Add architecture notes showing which app owns each model and which service is allowed to call it.

**Acceptance**
- Django starts with the existing project settings and URL configuration.
- Existing routes and tests remain compatible.
- App-boundary tests or import checks detect forbidden circular/dependency paths.
- No duplicate models or competing sources of truth are introduced.

### 3. Django Ninja API contracts

**Deliverables**
- Keep the existing `NinjaAPI` instance and `/api/v1/` prefix. Organize endpoints into registered routers by bounded context; do not register a second API instance for the same version.
- Define explicit request, response and pagination schemas. Validate path, query and body input at the API boundary.
- Standardize success and error contracts, including stable error codes, safe messages, field validation details and a correlation/request ID. Map authentication, authorization, not-found, conflict, rate-limit and unexpected errors consistently without exposing tracebacks, SQL or secrets.
- Keep business rules in application/domain services rather than route handlers.
- Generate and review the OpenAPI schema. Document compatibility rules and how future versions are introduced; do not create `/api/v2` until a real breaking-change requirement exists.
- Preserve the current health endpoints and response behavior relied on by Docker health checks.

**Acceptance**
- Tests cover router registration, schema validation, representative success/error responses, HTTP status codes and OpenAPI generation.
- Existing `/api/v1/health/live` and `/api/v1/health/ready` remain available.

### 4. FastAPI AI service and authenticated internal boundary

**Deliverables**
- Preserve `ai_service/app/main.py` as the FastAPI application entry point and retain `/health/live` and `/health/ready`.
- Split AI routes, configuration, provider adapters, internal-client code and service logic into clear modules without moving the entry point.
- Version AI business endpoints under `/ai/v1/`; keep the existing health paths stable.
- Define service-to-service authentication using short-lived, signed service credentials with issuer, audience, expiry and rotation rules. Reject missing, invalid, expired and wrong-audience credentials. Do not invent a custom cryptographic scheme.
- Define a typed internal request context for correlation ID and, when later issued by Django, verified actor/tenant/branch context. Context supplied by a model or untrusted client is never proof of authorization.
- Route all business reads and writes through authenticated Django APIs or approved tools. Django rechecks the current user's authorization at execution time.
- **Do not give the AI container Django's database URL, PostgreSQL credentials, Django secret key or direct database network access.** Remove broad `.env` injection from the AI container and pass only an explicit allowlist of AI-required settings/secrets. Segment Compose networking so PostgreSQL is reachable only from the Django API/worker network; AI may reach the authenticated internal API and its explicitly required infrastructure, but not PostgreSQL.
- Keep AI-owned operational state separate from hotel business records. Any AI-owned persistence requires an explicit schema/ownership decision.

**Acceptance**
- Integration tests prove authenticated internal calls succeed and missing/invalid/expired credentials fail.
- Compose/configuration tests prove the AI service receives no business database credentials and has no network path to PostgreSQL.
- The AI service has no ORM models, SQL client or production business-table connection path.

### 5. PostgreSQL, transactions, migrations and data access

**Deliverables**
- Keep PostgreSQL as the single authoritative relational database and Django ORM as the normal persistence interface.
- Establish conventions for `transaction.atomic()`, row locking where concurrency requires it, database constraints, foreign keys, timezone-aware timestamps and exact decimal money values.
- Use database constraints for invariants that must hold under concurrent requests; do not rely only on serializer/form validation.
- Add indexes only for identified query patterns and verify important indexes with query plans; avoid speculative or duplicate indexes.
- Require reviewed, additive Django migrations. Test fresh installation, upgrade from the Phase 0 schema and safe rollback where rollback is supported.
- Keep pgvector available in the platform baseline, but defer knowledge chunks, embeddings and retrieval implementation to Phase 4.
- Defer full PostgreSQL RLS and user/branch authorization enforcement to Phase 2, when verified membership and branch identity exist. Phase 1 must not add placeholder RLS policies that provide a false security guarantee.

**Acceptance**
- Transaction, constraint and migration tests run against PostgreSQL, not SQLite substitutes.
- `makemigrations --check --dry-run` reports no uncommitted model changes.
- Existing Phase 0 data and migrations remain usable.

### 6. Redis and Celery foundations

**Deliverables**
- Retain the existing Redis service and configured Redis roles for cache, Celery broker and result backend. Keep host-published development ports separate from Docker-internal service addresses.
- Define cache key namespaces, TTL rules, serialization limits and invalidation conventions. Do not store durable business records or long-lived authorization decisions in Redis.
- Create a common Celery task base/configuration for bounded retries, exponential backoff with jitter where appropriate, retryable-vs-permanent error classification, time limits and structured task logging.
- Define an explicit task context envelope for correlation ID and tenant/branch identifiers when available. Background workers must not infer tenant context from global state.
- Define idempotency behavior for side-effecting tasks. Use a stable idempotency key and an atomic claim/lock or durable uniqueness constraint appropriate to the operation; document lock expiry and crash/retry behavior. Do not claim that Celery's task ID alone guarantees exactly-once execution.
- Make task registration/discovery deterministic and ensure workers use the same settings and service boundaries as Django.
- Full tenant membership verification and tenant-safe task authorization are completed in Phase 2; Phase 1 establishes the propagation contract and tests it with synthetic context.

**Acceptance**
- Tests cover cache namespacing/expiry, task context propagation, duplicate delivery, retry limits, permanent failures and worker startup.
- No task can silently execute without its required context or idempotency policy.

### 7. Logging, correlation and health/readiness

**Deliverables**
- Emit structured logs from Django, FastAPI and Celery with timestamp, severity, service, environment, correlation/request ID and outcome/duration fields.
- Generate a correlation ID when absent; validate and propagate it across Django-to-AI and task boundaries. Do not blindly trust arbitrary oversized or malformed client IDs.
- Redact credentials, tokens, provider keys, database URLs and sensitive guest content. Do not log full prompts or request bodies by default.
- Keep liveness separate from readiness. Liveness reports that the process is running; readiness checks only mandatory dependencies for that service and returns a non-success status when unavailable.
- Correct the AI readiness implementation so it does not report ready unconditionally when a required dependency is unavailable. Optional external model-provider outages should be represented in provider health, not automatically make the whole service unready unless the service contract explicitly requires a provider.
- Add structured provider/task health and operational metrics contracts without requiring a production observability vendor in Phase 1.

**Acceptance**
- Tests verify correlation ID creation/propagation, malformed ID handling, sensitive-field redaction, liveness independence and readiness failure when required dependencies are down.
- Existing Compose health-check URLs continue to work.

### 8. Private S3-compatible storage abstraction

**Deliverables**
- Define a storage interface for private object upload, metadata lookup, authorized download and deletion; keep S3-compatible implementation details behind an adapter.
- Configure endpoint, bucket, region, credentials and encryption settings through environment/secret configuration. Never hard-code credentials.
- Default to private buckets/objects. Use short-lived signed URLs only after application authorization; never expose public object URLs by default.
- Define tenant-prefixed object-key conventions and safe filename/content-type/size validation. Do not trust client-supplied object keys.
- Provide a fake/in-memory adapter for deterministic tests. Local development may use an approved S3-compatible emulator, but must not require production credentials.
- Keep document extraction, malware scanning pipeline and RAG ingestion in Phase 4; Phase 1 delivers the storage boundary only.

**Acceptance**
- Adapter contract tests cover upload, retrieval, deletion, invalid metadata, unauthorized access and signed URL expiry.
- Tests do not require a live cloud bucket; production bucket privacy is verified by deployment configuration review.

### 9. Minimal tenant root and white-label branding foundation

**Deliverables**
- Introduce only the minimal tenant root required for tenant-scoped branding, consistent with the existing data design where Hotel is the tenant root. Do not create a second competing `Tenant`, `Organization` or `Hotel` identity model.
- Add a tenant-owned branding configuration with validated logo/asset references, color tokens, typography tokens, assistant name/avatar and welcome message, plus a configuration version/update timestamp.
- Store branding assets through the private storage abstraction. Store object references, not public URLs or binary files, in relational records.
- Enforce tenant ownership in branding service/query operations and object-key construction. Branding is presentation configuration and must never grant permissions or alter provider/tool authorization.
- Keep branch-specific overrides, branding administration roles, membership checks, audit policy and full tenant lifecycle for Phase 2. Phase 1 may use controlled internal/test fixtures until Phase 2 identity exists.
- Verify two synthetic hotels can hold and retrieve distinct branding without one hotel's lookup or asset reference resolving to the other hotel's data.

**Acceptance**
- Database constraints and service tests prove branding records have exactly one tenant owner and cross-tenant lookups return no data.
- No default/shared branding record can accidentally overwrite another hotel's configuration.
- The Phase 2 plan extends this tenant root; it must not recreate it.

### 10. Common Gemini and Groq provider contract

**Deliverables**
- Define one provider protocol/interface and normalized request, response, usage, health and error types.
- Implement separate Google Gemini and Groq adapters behind that contract. Provider SDK calls exist only in the AI service; Django business apps do not call provider SDKs directly.
- Implement server-side provider/model routing from platform configuration and an allowlist. Tenants cannot submit API keys, arbitrary endpoints or unapproved model identifiers.
- Normalize timeout, authentication, quota/rate-limit, unavailable-provider and malformed-output errors. Apply bounded retries only to retryable failures.
- Define usage metadata (provider, model, input/output token counts when available, latency, outcome and correlation ID) without persisting unnecessary prompt/response content.
- Define health checks that do not expose credentials and do not require a paid live provider call for ordinary CI.
- Define safe fallback rules: fallback only to an explicitly approved provider/model compatible with the request's data classification and task. Never silently downgrade policy or send restricted data to an unapproved provider.
- Load provider credentials from server-side secrets. Never return or log credentials.
- Do not introduce agent orchestration, LangGraph supervisors or business tools in this phase; those remain in later phases.

**Acceptance**
- Both adapters pass the same contract test suite using mocked provider responses.
- Tests cover success, schema validation, malformed output, timeout, rate limit/quota, provider outage, retry bounds, usage metadata, allowlisting and safe fallback.
- CI passes without real Gemini/Groq credentials. Live-provider smoke tests are optional, explicitly separated and never represented as CI evidence.

### 11. Phase 1 test and delivery evidence

The Phase 1 pull request must include:
- A baseline inventory and short architecture decision record for service boundaries, internal authentication, tenant root/branding ownership, storage and provider routing.
- Unit tests for schemas, services, adapters, task policy, cache helpers and error mapping.
- PostgreSQL integration tests for migrations, constraints and transactions.
- Redis/Celery integration tests for cache behavior, retries, duplicate delivery and context propagation.
- Django Ninja and FastAPI API tests, including internal authentication.
- Compose configuration checks proving the AI service cannot connect to PostgreSQL and does not receive database secrets.
- Storage adapter contract tests and Gemini/Groq provider contract tests.
- Regression tests for existing health routes, current startup commands and existing API behavior.
- CI evidence with exact commands and pass/fail/skip counts. Tests requiring external credentials must be clearly marked as optional and not counted as passing when skipped.

### Phase 1 exit gate

Phase 1 is complete only when all of the following are demonstrated in code and automated tests:

1. Existing Phase 0 startup, service names, health routes, database volumes and committed migrations remain compatible; no unrelated containers or data are touched by development tooling.
2. Django app boundaries and API contracts are documented, implemented and tested without duplicate API instances or breaking the established `/api/v1/` routes.
3. FastAPI internal endpoints reject unauthenticated/invalid service calls. The AI service has neither database credentials nor a network path to PostgreSQL or production business tables.
4. PostgreSQL transaction, constraint, indexing and additive migration conventions are implemented and verified against PostgreSQL.
5. Redis/Celery cache, retry, idempotency and task-context foundations pass integration tests.
6. Structured logging, correlation propagation, redaction and truthful liveness/readiness checks pass tests.
7. Private S3-compatible storage contract and adapter tests pass.
8. Tenant-owned branding exists, and two synthetic tenants are proven unable to read or overwrite each other's branding or assets.
9. Gemini and Groq implement the same provider contract; routing, usage/health reporting, error normalization and safe fallback are tested without requiring live credentials.
10. CI and regression tests pass, and the project owner approves the recorded evidence.

**Explicitly out of scope for Phase 1:** custom user model and account lifecycle; organization/branch/membership administration; RBAC; full tenant/branch authorization and RLS; hotel operations; RAG ingestion/retrieval; MCP tools and LangGraph agents; production deployment. These remain in their assigned later phases.

## Phase 2 — Identity, authorization, white-label tenancy and isolation

- Custom Django user model, authentication and account lifecycle.
- Organizations, hotels, branches, memberships and tenant lifecycle.
- RBAC and fine-grained permissions.
- Verified tenant and branch context resolution.
- PostgreSQL Row-Level Security and tenant-safe query/service patterns.
- White-label branding permissions and audit trail.
- Tenant-scoped AI identity, conversation and memory foundations.
- Tenant-safe Redis keys, Celery jobs, object storage and internal service context.
- Cross-tenant and cross-branch security tests.

**Exit gate:** deliberate cross-tenant and cross-branch attacks fail across APIs, database, cache, storage, jobs and AI context. Users can access only authorized tenants and branches.

## Phase 3 — Hotel operations

- Hotels, branches, room types, rooms and room statuses.
- Guest profiles and privacy-controlled guest preferences.
- Reservations, availability, allocation and reservation lifecycle.
- Reception workflows, check-in and checkout.
- Housekeeping and maintenance workflows.
- Manual finance records and operational audit/business events.

**Exit gate:** core workflows pass business, concurrency, permission and tenant-isolation tests.

## Phase 4 — Tenant knowledge and RAG

- Private document ingestion and S3-compatible storage.
- Extraction, validation, versioning and chunking.
- Embeddings and PostgreSQL pgvector.
- Tenant- and branch-filtered semantic/hybrid retrieval.
- Citations, source traceability and retrieval evaluation.
- Prompt-injection defenses and document access policies.

**Exit gate:** retrieval cannot expose another tenant or unauthorized branch; citations are traceable; untrusted document content cannot override system or authorization policy.

## Phase 5 — MCP and initial tenant AI agents

- Secure MCP servers, resources, tools and contracts.
- LangGraph supervisor and agent orchestration foundation.
- Gemini/Groq provider routing under platform policy.
- Tenant-branded AI conversations and approval workflows.
- Hotel operations assistant.
- Room recommendation agent.
- Semantic search assistant.
- Reporting, knowledge, reservation and reception workflows as authorized tools/agents.

**Exit gate:** initial agents complete authorized workflows through audited tools; tenant/branch isolation, approval, provider failure and refusal paths pass tests.

## Phase 6 — Specialist agents and coordinated workflows

- Housekeeping coordinator.
- Revenue and occupancy agent.
- Internal workflow agent.
- Finance, customer support, email and other approved specialist agents.
- Cross-agent task coordination, handoffs and approval workflows.
- Per-agent permissions, limits, observability and failure recovery.

**Exit gate:** specialist boundaries, permissions, tenant/branch data scope, handoffs and audit trails pass end-to-end tests.

## Phase 7 — Predictive intelligence

- Occupancy and demand forecasting.
- Revenue and operational trend analysis.
- Housekeeping workload optimization.
- Pricing and occupancy recommendations.
- Forecast confidence, assumptions and explainability.
- Human decision authority for consequential pricing or operational changes.

**Exit gate:** data quality, evaluation methodology, uncertainty communication and human oversight are approved. Predictions are validated against suitable historical/test data.

## Phase 8 — Comprehensive testing and security validation

- Full unit, integration, API, end-to-end and regression testing.
- Cross-tenant and cross-branch penetration-style test scenarios.
- Authentication, authorization, RLS and data-leakage assessment.
- AI quality, safety, prompt-injection and tool-authorization evaluation.
- Gemini/Groq reliability, quota, fallback and data-handling tests.
- Performance, concurrency and load testing.
- Backup restoration and disaster-recovery exercises.
- Dependency, container and configuration security checks.

**Exit gate:** release-candidate quality gates pass; critical/high-severity findings are resolved or formally accepted; test evidence is recorded.

## Phase 9 — Production deployment and launch

- Production Docker images and deployment configuration.
- Production secrets management and environment separation.
- Database migration and release procedures.
- TLS, domain, reverse-proxy and network security configuration.
- Production PostgreSQL, Redis, Celery and private object-storage configuration.
- Centralized logs, metrics, tracing, dashboards and alerting.
- Backup schedules, restore verification and disaster-recovery runbooks.
- Deployment, rollback and incident-response procedures.
- Tenant onboarding, initial white-label setup and operational support procedures.
- Controlled launch, smoke tests and production acceptance.

**Exit gate:** production environment is deployed securely; monitoring and alerting are active; backups are restorable; rollback and incident procedures are tested; launch approval is documented.

## Phase 10 — Post-launch optimization, scale and continuous improvement

- Monitor real-world performance, reliability, costs and service-level objectives.
- Optimize Django APIs, database queries, indexes, connection pooling and caching.
- Scale FastAPI AI workers, Celery workers and infrastructure according to measured demand.
- Improve Gemini/Groq routing, model selection, quotas and cost controls without weakening data policies.
- Continuously evaluate agent quality, retrieval quality, hallucination rates and tool success.
- Improve tenant onboarding, branding controls, configuration management and administration.
- Introduce capacity planning, tenant usage analytics and platform-level operational reporting using appropriately aggregated data.
- Conduct recurring security reviews, dependency updates, backup drills and disaster-recovery exercises.
- Prioritize product improvements from feedback while preserving tenant isolation and backward compatibility.

**Exit gate:** optimization changes are evidence-based, regression/security gates remain green, capacity and reliability targets are reviewed, and ongoing ownership is established.

## Cross-phase non-negotiable requirements

1. **White-label:** every hotel tenant receives its own customizable AI experience, including logo, colors, typography, assistant identity and welcome message.
2. **Tenant isolation:** tenant conversations, memory, knowledge, embeddings, guest information, operational data, files, caches, jobs, agent runs and audit visibility must not be shared across tenants.
3. **Branch isolation:** every request and AI tool execution must respect the user's authorized branch scope.
4. **Authorization:** AI agents act within the authenticated user's permissions; agents cannot elevate privileges or bypass approvals.
5. **Provider support:** integrate both Google Gemini API and Groq through a provider abstraction. Provider credentials are platform-managed secrets; tenant preferences may select only approved models.
6. **Provider data protection:** send only the minimum authorized context to an approved provider. Review provider retention, processing and transfer terms before production.
7. **AI capabilities:** support hotel operations, room recommendations, housekeeping coordination, revenue/occupancy analysis, pgvector semantic search, internal workflows and tenant-safe automation.
8. **Auditability:** sensitive actions, approvals, provider usage and agent tool executions must be traceable.
9. **No false completion claims:** documentation and generated code do not prove a feature works. Require tests and review evidence.
10. **Human approval:** pricing changes and other sensitive or consequential actions require an authorized human decision unless a separately approved policy explicitly permits otherwise.

## Change control

A phase may be split into smaller milestones without changing the phase numbering. Scope additions, technology changes, phase reorderings and changes to tenant security boundaries must be recorded with rationale, impact and project-owner approval.
