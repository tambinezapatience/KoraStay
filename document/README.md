# Kora Stay Documentation

This directory is the documentation source of truth for Kora Stay. Read these documents before designing, implementing, changing, or deploying the platform.

## Document index

| Document | Purpose |
|---|---|
| [PRD.md](PRD.md) | Product vision, users, requirements, scope and acceptance |
| [DESIGN.md](DESIGN.md) | Product experience, interface principles and workflows |
| [ARCHITECTURE.md](ARCHITECTURE.md) | System boundaries, services and technical architecture |
| [DATABASE.md](DATABASE.md) | Data model, tenant ownership, integrity and persistence |
| [API.md](API.md) | API conventions, endpoints and service contracts |
| [AUTHENTICATION.md](AUTHENTICATION.md) | Identity, sessions, authorization and tenant context |
| [FEATURES.md](FEATURES.md) | Functional feature catalogue and behavior |
| [AGENTS.md](AGENTS.md) | Engineering-agent instructions and repository rules |
| [MCP.md](MCP.md) | Model Context Protocol tools and security |
| [INTEGRATIONS.md](INTEGRATIONS.md) | Gemini, email, storage and external integrations |
| [PLAN.md](PLAN.md) | Delivery phases, dependencies and exit gates |
| [SETUP.md](SETUP.md) | Local development prerequisites and setup procedure |
| [TESTING.md](TESTING.md) | Test strategy, quality gates and acceptance testing |
| [DEBUG.md](DEBUG.md) | Debugging, incident investigation and troubleshooting |

## Project baseline

Kora Stay is a multi-tenant, AI-assisted hotel-management SaaS. The core platform is a Python modular monolith built with Django and Django Ninja. A separately deployable FastAPI service hosts AI orchestration. PostgreSQL is the system of record; Redis supports caching and coordination; Celery handles asynchronous jobs. Gemini is the primary LLM provider, LangGraph coordinates agents, and MCP exposes narrowly authorized tools.

The AI service must never query production business tables directly. Business data access and mutations go through authenticated, tenant-aware Django services or explicitly registered MCP tools.

## Documentation governance

- These documents describe intended behavior and approved baseline decisions, not proof that a feature is implemented.
- If implementation and documentation disagree, stop and resolve the discrepancy; do not silently choose one.
- Record material architecture or scope changes in the relevant document and explain their rationale.
- Mark assumptions and pending decisions explicitly.
- Do not claim tests, integrations, or deployments succeeded unless they were actually run and verified.
- Keep secrets, real guest data, access tokens and production credentials out of documentation and source control.
