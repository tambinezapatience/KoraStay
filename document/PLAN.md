# Kora Stay Backend Delivery Roadmap

## Delivery rules

Develop Kora Stay in ordered, testable phases. Each phase must have an implementation plan, code review, automated tests, security review where applicable, and an explicit owner-approved exit gate. Do not mark a phase complete merely because code was generated. Record scope changes and architecture decisions.

**Phase 0 is the original setup phase and remains unchanged.** The additional phases extend the roadmap through Phase 10; they do not renumber or replace Phase 0.

## Phase 0 — Backend setup

Python environment; Django and Django Ninja initialization; separate FastAPI AI skeleton; PostgreSQL/pgvector; Redis; Celery; Docker Compose; environment/secrets template; initial health checks.

**Exit gate:** reproducible environment, services and connectivity verified, baseline tests pass, no secrets committed.

## Phase 1 — Core architecture and application foundation

**Status: IN PROGRESS**

- Modular Django architecture and clear application boundaries.
- Django Ninja API versioning, routers, schemas, validation and standardized errors.
- FastAPI AI service boundaries and authenticated internal communication.
- PostgreSQL transaction, migration, indexing and data-access conventions.
- Redis caching/coordination and Celery task, retry, idempotency and tenant-context foundations.
- Structured logging, correlation IDs, health/readiness checks and observability foundations.
- Private S3-compatible storage abstraction.
- Tenant-scoped white-label branding configuration and asset boundaries.
- Common provider interface for Google Gemini API and Groq, with server-side routing and usage/health contracts.

**Exit gate:** architecture contracts and service boundaries are implemented and tested; AI service has no direct production business-table access; branding configuration is tenant-scoped; Gemini and Groq share a defined provider contract.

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
