# Delivery Plan and Development Phases

## 1. Delivery approach

Build Kora Stay incrementally. Each phase has an explicit scope, tests and exit gate. Do not begin the next phase until the current phase is implemented, reviewed and accepted by the project owner.

The phases below preserve the approved baseline roadmap. Detailed sequencing may be adjusted only through a documented decision.

## Phase 1 — Infrastructure and foundation
- Python project structure.
- Django core and Django Ninja API.
- FastAPI AI service skeleton.
- PostgreSQL and pgvector.
- Redis configuration.
- Celery foundation.
- Docker Compose.
- Environment configuration and safe example file.
- Liveness/readiness health checks.
**Exit gate:** services start reproducibly; database and Redis connectivity are verified; health checks work; baseline tests pass; no secrets are committed.

## Phase 2 — Identity and multi-tenancy
- Authentication and account lifecycle.
- Hotels and branches.
- Employees and memberships.
- Roles and permissions.
- Tenant-aware service/query patterns.
- PostgreSQL RLS.
- Security and cross-tenant tests.
**Exit gate:** authenticated access and tenant isolation are demonstrated, including deliberate cross-tenant attack tests.

## Phase 3 — Hotel operations
- Room types and rooms.
- Guest records.
- Reservations and availability.
- Manual finance records.
- Check-in and checkout.
- Housekeeping and maintenance.
- Audit and business events.
**Exit gate:** core workflows pass business, concurrency, permission and tenant-isolation tests.

## Phase 4 — Hotel knowledge and RAG
- Secure document upload and private storage.
- Extraction, versioning and chunking.
- Embeddings and pgvector.
- Keyword plus vector hybrid retrieval and reranking.
- Tenant-specific knowledge.
- Citations and prompt-injection defenses.
**Exit gate:** retrieval is tenant-filtered before search, citations are traceable, and malicious document content cannot override policy.

## Phase 5 — MCP and initial AI agents
- Internal MCP servers and tool contracts.
- Email MCP integration foundation.
- Supervisor Agent.
- Reporting Agent.
- Knowledge Agent.
- Reservation Agent.
- Reception Agent.
- Email Agent.
**Exit gate:** agents complete authorized workflows through audited tools; approval and failure paths are tested.

## Phase 6 — Specialist agents
- Finance Agent.
- Housekeeping Agent.
- Customer Support Agent.
- Business Intelligence Agent.
- Marketing Agent.
- Cross-agent coordination and approval workflows.
**Exit gate:** specialist boundaries, permission checks, handoffs and audit trails pass end-to-end tests.

## Phase 7 — Predictive intelligence
- Occupancy forecasting.
- Revenue forecasting.
- Demand analysis.
- Housekeeping optimization.
- Pricing recommendations.
**Exit gate:** data quality, evaluation methodology, uncertainty communication and human oversight are approved.

## Phase 8 — Production readiness
- Security assessment and remediation.
- Tenant-isolation verification.
- AI quality and safety evaluation.
- Performance and load testing.
- Backup and disaster recovery.
- Monitoring and alerting.
- Deployment and rollback procedures.
**Exit gate:** production checklist is reviewed and signed off; operational ownership and incident procedures are established.

## 2. Change control

A phase may be split into smaller milestones. Scope additions, technology changes and phase reorderings must be recorded with rationale, impact and approval. Never mark a phase complete based solely on code generation.

## Authoritative phase numbering and revised scope

This section supersedes earlier phase numbering or conflicting scope in this document.

### Phase 0 — Backend setup
Python environment; Django and Django Ninja initialization; separate FastAPI AI skeleton; PostgreSQL/pgvector; Redis; Celery; Docker Compose; environment/secrets template; initial health checks. Exit: reproducible environment, services and connectivity verified, baseline tests pass, no secrets committed.

### Phase 1 — Core architecture and application foundation
Modular Django architecture; API versioning/contracts; FastAPI service boundaries and authenticated communication; database/migration conventions; Redis/Celery patterns; logging, correlation IDs, health/readiness and storage abstraction; tenant-scoped white-label branding configuration; common Gemini/Groq provider interfaces and routing contracts. Exit: architecture contracts tested, AI service has no direct business-table access, branding is tenant-scoped and provider interface is defined.

### Phase 2 — Identity, authorization, white-label tenancy and isolation
Custom user model; authentication/account lifecycle; organizations, hotels, branches and memberships; RBAC; tenant/branch context; PostgreSQL RLS; branding permissions/audit; tenant-scoped AI identity, conversation and memory foundations; tenant-safe cache, jobs, files and internal service context. Exit: deliberate cross-tenant and cross-branch attacks fail across APIs, database, cache, storage, jobs and AI context.

### Phase 3 — Hotel operations
Rooms, room types/status; guests and preferences; reservations/availability; reception/check-in/check-out; housekeeping/maintenance; manual finance records and audit events.

### Phase 4 — Tenant knowledge and RAG
Private document ingestion; extraction/versioning/chunking; embeddings and pgvector; tenant/branch-filtered retrieval and citations; prompt-injection defenses.

### Phase 5 — MCP and initial tenant AI agents
MCP tools; LangGraph supervisor; Gemini/Groq provider routing; tenant-branded conversations; hotel operations, room recommendation and semantic search capabilities; reporting, knowledge, reservation and reception workflows; approvals.

### Phase 6 — Specialist agents
Housekeeping coordinator; revenue and occupancy agent; internal workflow agent; finance, customer support, email and other approved specialists; cross-agent coordination and approvals.

### Phase 7 — Predictive intelligence
Occupancy/demand forecasting; revenue insights; housekeeping optimization; pricing and occupancy recommendations with human decision authority.

### Phase 8 — Testing and production readiness
Full regression, tenant isolation/security assessment, Gemini/Groq reliability and data-handling review, AI evaluation, performance/load, backup/recovery, monitoring, deployment and rollback.
