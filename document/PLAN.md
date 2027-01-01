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
